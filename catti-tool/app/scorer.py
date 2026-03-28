"""
CATTI二级笔译评分引擎
按官方评分标准进行AI评阅
"""

import json
import re
from typing import Dict, List, Tuple

class TranslationScorer:
    """翻译评分引擎"""

    # 常见错误模式
    ERROR_PATTERNS = {
        '长难句': [
            (r'\.{3,}', '滥用省略号'),
            (r'[^。！？；][。！？；]{2,}', '标点使用不当'),
            (r'[^，]\s{0,3},[^，\s]', '从句嵌套过深'),
        ],
        '中式表达': [
            (r'学习.{0,10}工作', '中式搭配'),
            (r'很.{0,4}的', '冗余修饰'),
            (r'\d+个\w+', '数量词堆砌'),
        ],
        '用词术语': [
            (r'软件|software|计算机', '术语需统一'),
        ],
        '逻辑混乱': [
            (r'\b但是\b.*\b因为\b', '因果倒置'),
            (r'\b虽然\b.*\b所以\b', '转折矛盾'),
        ]
    }

    # 常见误译关键词（英译汉）
    EC_MISTRANSLATIONS = {
        'policy': ['政策', '方针'],
        'development': ['发展', '开发'],
        'economy': ['经济', '节约'],
        'society': ['社会', '协会'],
    }

    # 常见误译关键词（汉译英）
    CE_MISTRANSLATIONS = {
        '改革开放': ['reform and opening-up', 'reform and open-up'],
        '可持续发展': ['sustainable development', 'continuable development'],
        '互利共赢': ['win-win', 'mutual win'],
    }

    def __init__(self):
        self.weights = {
            'accuracy': 0.4,
            'fluency': 0.3,
            'logic': 0.2,
            'format': 0.1
        }

    def score(self, original_text: str, user_translation: str,
              direction: str) -> Tuple[Dict, List[Dict], str]:
        """
        评分主函数
        返回: (分数详情, 错误列表, 优化译文)
        """
        errors = []

        # 1. 准确性评分
        accuracy_score, acc_errors = self._score_accuracy(
            original_text, user_translation, direction
        )
        errors.extend(acc_errors)

        # 2. 流畅性评分
        fluency_score, flu_errors = self._score_fluency(
            user_translation, direction
        )
        errors.extend(flu_errors)

        # 3. 逻辑性评分
        logic_score, log_errors = self._score_logic(
            user_translation, direction
        )
        errors.extend(log_errors)

        # 4. 规范性评分
        format_score, fmt_errors = self._score_format(
            user_translation, direction
        )
        errors.extend(fmt_errors)

        # 计算总分
        total = (
            accuracy_score * self.weights['accuracy'] +
            fluency_score * self.weights['fluency'] +
            logic_score * self.weights['logic'] +
            format_score * self.weights['format']
        )

        scores = {
            'total': round(total, 1),
            'accuracy': round(accuracy_score, 1),
            'fluency': round(fluency_score, 1),
            'logic': round(logic_score, 1),
            'format': round(format_score, 1)
        }

        # 生成优化译文
        optimized = self._generate_optimized(
            original_text, user_translation, direction, errors
        )

        return scores, errors, optimized

    def _score_accuracy(self, original: str, translation: str,
                        direction: str) -> Tuple[float, List[Dict]]:
        """准确性评分"""
        errors = []
        score = 100.0

        # 检查关键词漏译/误译
        key_terms = self._extract_key_terms(original, direction)
        translated_terms = self._extract_translated_terms(translation, direction)

        for term, expected_variants in key_terms.items():
            found = any(
                self._terms_match(term, translated)
                for translated in translated_terms
            )
            if not found:
                # 可能是漏译
                if self._is_key_term(term, original):
                    errors.append({
                        'type': '漏译',
                        'category': '用词术语',
                        'original': term,
                        'user_translation': '[未译出]',
                        'suggestion': f'应译出"{term}"'
                    })
                    score -= 3

        # 检查翻译错误
        if direction == 'ec':
            # 英译汉：检查常见误译
            for eng, zh_variants in self.EC_MISTRANSLATIONS.items():
                if eng.lower() in original.lower():
                    for zh in zh_variants:
                        if zh in translation:
                            errors.append({
                                'type': '误译',
                                'category': '用词术语',
                                'original': eng,
                                'user_translation': zh,
                                'suggestion': f'"{eng}"在此语境下的准确译法'
                            })
                            score -= 5
        else:
            # 汉译英
            for zh, en_variants in self.CE_MISTRANSLATIONS.items():
                if zh in original:
                    # 检查是否用了不规范的译法
                    for en in en_variants:
                        if en not in translation and zh in translation:
                            errors.append({
                                'type': '术语不规范',
                                'category': '用词术语',
                                'original': zh,
                                'user_translation': self._extract_ce_translation(translation, zh),
                                'suggestion': f'建议使用：{en_variants[0]}'
                            })
                            score -= 3

        return max(0, score), errors

    def _score_fluency(self, translation: str, direction: str) -> Tuple[float, List[Dict]]:
        """流畅性评分"""
        errors = []
        score = 100.0

        # 检测中式表达
        chinglish_patterns = [
            (r'学习.{0,15}工作', '学习工作 - 应改为"开展/推进工作"'),
            (r'很.{1,6}的', '冗余修饰"很...的"'),
            (r'我认为.{0,30}', '中式表达"我认为" - 英语应直接陈述'),
            (r'做好.{0,10}工作', '中式表达"做好...工作"'),
            (r'加强.{0,10}建设', '中式表达"加强...建设"'),
        ]

        for pattern, desc in chinglish_patterns:
            matches = re.findall(pattern, translation)
            if matches:
                for match in matches:
                    if direction == 'ce':  # 汉译英才检查这个
                        errors.append({
                            'type': '中式英语',
                            'category': '中式表达',
                            'original': match,
                            'user_translation': match,
                            'suggestion': desc
                        })
                        score -= 3

        # 检测长难句问题
        if len(translation) > 200:
            sentences = re.split(r'[。！？；]', translation)
            for sent in sentences:
                if len(sent) > 80:
                    errors.append({
                        'type': '句子过长',
                        'category': '长难句',
                        'original': sent[:50] + '...',
                        'user_translation': f'句子长度{len(sent)}字',
                        'suggestion': '建议拆分成长度不超过40字的短句'
                    })
                    score -= 2

        # 检测重复用词
        words = re.findall(r'\b\w+\b', translation)
        word_count = {}
        for w in words:
            w = w.lower()
            word_count[w] = word_count.get(w, 0) + 1

        for word, count in word_count.items():
            if count > 5 and len(word) > 2:
                errors.append({
                    'type': '词汇重复',
                    'category': '中式表达',
                    'original': word,
                    'user_translation': f'出现{count}次',
                    'suggestion': '注意用词多样性'
                })
                score -= 1

        return max(0, score), errors

    def _score_logic(self, translation: str, direction: str) -> Tuple[float, List[Dict]]:
        """逻辑性评分"""
        errors = []
        score = 100.0

        # 检测逻辑连接词矛盾
        contradictions = [
            (r'虽然.{0,30}但是', '"虽然...但是" 前后转折过于生硬'),
            (r'因为.{0,30}所以', '"因为...所以" 可简化为"因此"'),
            (r'然而.{0,30}因此', '然而和因此连用逻辑混乱'),
        ]

        for pattern, desc in contradictions:
            if re.search(pattern, translation):
                errors.append({
                    'type': '逻辑矛盾',
                    'category': '逻辑混乱',
                    'original': pattern,
                    'user_translation': '[检测到逻辑问题]',
                    'suggestion': desc
                })
                score -= 5

        # 检测指代不清
        pronouns = ['它', '他', '她', '这', '那', 'this', 'that', 'it', 'they']
        for pron in pronouns[:3] if direction == 'ec' else pronouns[3:]:
            if re.search(rf'\b{pron}\b.{{0,20}}\b{pron}\b', translation):
                # 简单检测重复指代
                pass  # 简化处理

        return max(0, score), errors

    def _score_format(self, translation: str, direction: str) -> Tuple[float, List[Dict]]:
        """规范性评分"""
        errors = []
        score = 100.0

        # 检测标点符号问题
        if direction == 'ec':
            # 英译汉应该用中文标点
            if '，' not in translation and len(translation) > 50:
                # 可能全文无逗号
                pass
            if '"' in translation or "'" in translation:
                errors.append({
                    'type': '标点不规范',
                    'category': '长难句',
                    'original': '西文引号',
                    'user_translation': '[使用了西文引号]',
                    'suggestion': '中文应使用《》或""'
                })
                score -= 2
        else:
            # 汉译英应该用英文标点
            if '，' in translation:
                errors.append({
                    'type': '标点不规范',
                    'category': '长难句',
                    'original': '中文逗号',
                    'user_translation': '[使用了中文标点]',
                    'suggestion': '英文应使用, 而非，'
                })
                score -= 2

        # 检测数字格式
        if re.search(r'\d{4}[年/-]\d{1,2}', translation):
            # 年月日格式
            pass

        return max(0, score), errors

    def _extract_key_terms(self, text: str, direction: str) -> Dict[str, List[str]]:
        """提取关键词及其可能译法"""
        terms = {}
        if direction == 'ec':
            # 从英文提取关键词（简化处理）
            important_words = ['policy', 'development', 'economy', 'society',
                             'international', 'cooperation', 'sustainable']
            for w in important_words:
                if w.lower() in text.lower():
                    terms[w] = []
        else:
            # 从中文提取关键词
            important_cn = ['发展', '改革', '合作', '可持续', '经济', '社会']
            for w in important_cn:
                if w in text:
                    terms[w] = []
        return terms

    def _extract_translated_terms(self, text: str, direction: str) -> List[str]:
        """提取译文中已翻的关键词"""
        return text.split()[:20]  # 简化处理

    def _extract_ce_translation(self, text: str, original: str) -> str:
        """提取汉译英中某词对应的译文"""
        # 简化处理
        return text[:50] + '...' if len(text) > 50 else text

    def _terms_match(self, term1: str, term2: str) -> bool:
        """判断两个术语是否匹配"""
        return term1.lower() in term2.lower() or term2.lower() in term1.lower()

    def _is_key_term(self, term: str, text: str) -> bool:
        """判断是否为关键词"""
        # 简化处理
        return len(term) > 4

    def _generate_optimized(self, original: str, translation: str,
                           direction: str, errors: List[Dict]) -> str:
        """生成优化译文"""
        # 这里简化处理，实际可以调用AI进行重写
        optimized = translation

        # 根据错误类型进行基本修正
        corrections = []
        for err in errors:
            if err['type'] == '误译' and 'suggestion' in err:
                corrections.append(err['suggestion'])

        if corrections:
            optimized += '\n\n【优化建议】\n' + '\n'.join(corrections)

        return optimized

    def generate_report(self, submissions: List[Dict]) -> Dict:
        """生成学习报告"""
        if not submissions:
            return {
                'total_practices': 0,
                'avg_score': 0,
                'error_distribution': {},
                'weakest_area': '',
                'suggestions': []
            }

        total = sum(s['total_score'] for s in submissions if s.get('total_score'))
        avg = total / len(submissions) if submissions else 0

        # 错误类型统计
        error_dist = {}
        for s in submissions:
            if s.get('error_log'):
                errors = json.loads(s['error_log'])
                for err in errors:
                    cat = err.get('category', '其他')
                    error_dist[cat] = error_dist.get(cat, 0) + 1

        # 找出最弱项
        weakest = min(
            ['accuracy', 'fluency', 'logic', 'format'],
            key=lambda x: sum(s.get(x + '_score', 0) for s in submissions) / len(submissions) if submissions else 100
        ) if submissions else 'accuracy'

        weakest_map = {
            'accuracy': '准确性',
            'fluency': '流畅性',
            'logic': '逻辑性',
            'format': '规范性'
        }

        suggestions = {
            'accuracy': ['加强术语积累', '注意上下文语境', '核对原文避免漏译'],
            'fluency': ['减少中式表达', '注意句式多样性', '避免词汇重复'],
            'logic': ['理清句间关系', '合理使用连接词', '检查前后一致性'],
            'format': ['统一术语风格', '注意标点规范', '检查数字格式']
        }

        return {
            'total_practices': len(submissions),
            'avg_score': round(avg, 1),
            'error_distribution': error_dist,
            'weakest_area': weakest_map.get(weakest, '准确性'),
            'suggestions': suggestions.get(weakest, [])
        }


# 单例
scorer = TranslationScorer()
