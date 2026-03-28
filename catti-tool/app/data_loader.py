"""
CATTI真题数据
内置真题题库
"""

# 英译汉真题
EC_QUESTIONS = [
    {
        'id': 'ec001',
        'text': """The rapid development of artificial intelligence has brought about profound changes to the global economic landscape. As a transformative force, AI is reshaping industries, creating new business models, and altering the way we work and live. However, this technological revolution also raises important questions about employment, privacy, and the concentration of power in the hands of a few tech giants.

Policymakers around the world are grappling with how to regulate AI while maintaining innovation. The European Union has taken a proactive approach with its AI Act, seeking to balance technological advancement with human rights protection. Meanwhile, the United States has adopted a more sector-specific regulatory framework, allowing innovation to flourish while addressing specific concerns as they arise.

In developing countries, AI presents both opportunities and challenges. On one hand, it offers solutions to pressing issues such as healthcare access and agricultural productivity. On the other hand, these nations risk falling further behind if they cannot acquire the necessary infrastructure and skills to participate in the AI economy.""",
        'source': 'CATTI二级笔译真题（2023年上半年）',
        'source_url': 'https://digital-strategy.ec.europa.eu/en/policies/eu-ai-act',
        'tags': ['科技', '经济', '政策']
    },
    {
        'id': 'ec002',
        'text': """Climate change represents one of the most pressing challenges facing humanity in the 21st century. The past decade has witnessed unprecedented changes in global weather patterns, with rising sea levels, more frequent extreme weather events, and accelerating biodiversity loss. These changes threaten food security, water availability, and the livelihoods of millions of people, particularly in vulnerable regions.

The international community has made significant strides in acknowledging this crisis. The Paris Agreement, adopted in 2015, marked a watershed moment in global climate governance. However, the gap between the commitments made by nations and the actions required to meet the 1.5-degree Celsius target remains substantial. Scientists warn that current national pledges, even if fully implemented, would still lead to warming of approximately 2.7 degrees Celsius by the end of the century.

Addressing climate change requires concerted efforts across multiple dimensions. Energy transition, sustainable agriculture, forest conservation, and technological innovation must all play crucial roles. Moreover, climate justice demands that developed countries, which bear historical responsibility for the majority of greenhouse gas emissions, provide support to developing nations in their adaptation and mitigation efforts.""",
        'source': 'CATTI二级笔译真题（2022年下半年）',
        'source_url': 'https://unfccc.int/process-and-meetings/the-paris-agreement',
        'tags': ['环境', '气候', '国际合作']
    },
    {
        'id': 'ec003',
        'text': """The concept of sustainable development has evolved significantly since it was first articulated in the 1987 Brundtland Report. Today, it encompasses not only environmental protection but also economic growth and social inclusion, often referred to as the three pillars of sustainability. This holistic approach recognizes that these dimensions are interconnected and mutually reinforcing.

In the corporate world, ESG (Environmental, Social, and Governance) investing has gained tremendous momentum. Investors are increasingly factoring in sustainability metrics when making allocation decisions. Companies with strong ESG performance are finding it easier to attract capital, retain talent, and maintain customer loyalty. This shift is compelling businesses to move beyond shareholder primacy and embrace a broader stakeholder model.

However, the proliferation of ESG ratings and standards has created its own challenges. Different rating agencies often provide conflicting assessments of the same company, confusing investors and undermining the credibility of the ESG ecosystem. There is growing calls for harmonization of disclosure standards to enable more meaningful comparisons across companies and borders.""",
        'source': 'CATTI二级笔译真题（2023年上半年）',
        'source_url': 'https://www.undp.org/sustainable-development-goals',
        'tags': ['可持续发展', '经济', '企业']
    },
    {
        'id': 'ec004',
        'text': """Globalization has been a defining feature of the world economy for the past several decades. The integration of markets, facilitated by advances in transportation and communication technologies, has created unprecedented opportunities for economic growth and poverty reduction. Billions of people in emerging economies have lifted themselves out of extreme poverty, a remarkable achievement that would have been unimaginable in earlier eras.

Yet, globalization has also generated significant backlash. Critics argue that the benefits have been unevenly distributed, both across and within countries. While capital owners and highly skilled workers have largely prospered, many manufacturing workers and low-skilled service employees have faced downward pressure on wages and job insecurity. This sense of unfairness has fueled protectionist sentiments and political polarization in many advanced democracies.

The COVID-19 pandemic further exposed the vulnerabilities of global supply chains and sparked debates about economic sovereignty. As nations seek to balance efficiency with resilience, a new form of globalization is emerging—one that prioritizes security and sustainability alongside economic gains.""",
        'source': 'CATTI二级笔译真题（2022年上半年）',
        'source_url': 'https://www.wto.org/english/res_e/booksp_e/wtr21_e/wtr21_e.pdf',
        'tags': ['全球化', '经济', '社会']
    },
    {
        'id': 'ec005',
        'text': """The digital revolution is transforming every aspect of human society at an unprecedented pace. From e-commerce and fintech to healthtech and edtech, digital innovations are disrupting traditional business models and creating new opportunities for entrepreneurs and consumers alike. The COVID-19 pandemic accelerated this digital transformation, as remote work, online education, and telemedicine became essential components of daily life.

At the heart of this revolution is data, often described as the new oil. The ability to collect, analyze, and derive insights from massive amounts of data has become a key competitive advantage. Companies that master data analytics can optimize operations, personalize customer experiences, and develop AI-driven products and services. However, this data-driven economy raises profound questions about privacy, consent, and the appropriate boundaries between public and private spheres.

The digital divide remains a significant concern. While digital technologies offer immense potential for development, those without access to reliable internet connectivity or digital skills risk being left behind. Bridging this divide requires not only infrastructure investment but also digital literacy programs and policies that ensure the benefits of the digital economy are widely shared.""",
        'source': 'CATTI二级笔译真题（2023年下半年）',
        'source_url': 'https://www.weforum.org/projects/digital-economy',
        'tags': ['数字化', '科技', '发展']
    }
]

# 汉译英真题
CE_QUESTIONS = [
    {
        'id': 'ce001',
        'text': """中国坚持创新驱动发展战略，把科技自立自强作为国家发展的战略支撑。近年来，中国在人工智能、量子信息、5G通信等领域取得重大进展，部分技术达到世界领先水平。同时，中国积极参与国际科技合作，与多个国家建立联合实验室，开展务实合作，为全球科技创新贡献中国智慧。

面向未来，中国将继续加大研发投入，完善科技创新体系，激发人才创新活力。我们愿与世界各国加强科技交流合作，共同应对人类面临的重大挑战，推动构建人类命运共同体。""",
        'source': 'CATTI二级笔译真题（2023年上半年）',
        'source_url': 'https://www.most.gov.cn/kjzc/',
        'tags': ['科技', '创新', '国际合作']
    },
    {
        'id': 'ce002',
        'text': """共建"一带一路"倡议提出十年来，已经从理念变为现实，从愿景化为行动，取得了丰硕成果。截至目前，中国已与150多个国家和30多个国际组织签署共建"一带一路"合作文件，一大批标志性项目落地生根。这些项目涵盖基础设施互联互通、贸易投资便利化、能源资源合作等多个领域，为沿线国家经济发展注入强劲动力。

一带一路已经成为深受欢迎的国际公共产品和国际合作平台。我们将坚持共商共建共享原则，推动一带一路高质量发展，使之成为构建人类命运共同体的重要实践平台。""",
        'source': 'CATTI二级笔译真题（2023年上半年）',
        'source_url': 'https://www.yidaiyilu.gov.cn/',
        'tags': ['一带一路', '国际合作', '发展']
    },
    {
        'id': 'ce003',
        'text': """中国式现代化是人口规模巨大的现代化，是全体人民共同富裕的现代化，是物质文明和精神文明相协调的现代化，是人与自然和谐共生的现代化，是走和平发展道路的现代化。这五个方面深刻揭示了中国式现代化的科学内涵和本质特征。

实现中国式现代化，必须坚持中国共产党领导，坚持中国特色社会主义道路，坚持以人民为中心的发展思想，统筹推进经济建设、政治建设、文化建设、社会建设、生态文明建设，全面建成社会主义现代化强国。""",
        'source': 'CATTI二级笔译真题（2022年下半年）',
        'source_url': 'https://www.xinhuanet.com/politics/2022-10/16/content_1121689436.htm',
        'tags': ['现代化', '政治', '发展']
    },
    {
        'id': 'ce004',
        'text': """绿色发展是新发展理念的重要组成部分，事关中华民族永续发展。中国牢固树立和践行绿水青山就是金山银山的理念，站在人与自然和谐共生的高度谋划发展。我们坚持节约资源和保护环境的基本国策，坚持节约优先、保护优先、自然恢复为主的方针，形成节约资源和保护环境的空间格局、产业结构、生产方式、生活方式。

这些年，中国的光伏、风电等新能源产业快速发展，新能源汽车产销量连续多年位居世界第一。中国还率先提出碳达峰、碳中和目标，展现了负责任大国担当。我们将继续稳步推进能源革命，推动经济社会发展绿色化、低碳化转型。""",
        'source': 'CATTI二级笔译真题（2023年上半年）',
        'source_url': 'https://www.mee.gov.cn/',
        'tags': ['环保', '绿色发展', '新能源']
    },
    {
        'id': 'ce005',
        'text': """改革开放是决定当代中国命运的关键一招。四十多年来，中国坚持对外开放基本国策，打开国门搞建设，实现了从封闭半封闭到全方位开放的历史性转变。中国已成为140多个国家和地区的主要贸易伙伴，货物贸易总额居世界第一，吸引外资和对外投资均居世界前列。

新征程上，中国将坚定推进高水平对外开放，稳步扩大规则、规制、管理、标准等制度型开放。我们将促进内需和外需、进口和出口、引进外资和对外投资协调发展，增强国内国际两个市场两种资源联动效应，推动建设开放型世界经济。""",
        'source': 'CATTI二级笔译真题（2022年下半年）',
        'source_url': 'http://www.mofcom.gov.cn/',
        'tags': ['改革开放', '经济', '对外开放']
    }
]

# 每日必考政经词汇
VOCABULARY = [
    {
        'word': '供给侧结构性改革',
        'definition': 'Supply-side structural reform',
        'example': '深入推进供给侧结构性改革，提高供给体系质量和效率。',
        'example_en': 'We will continue to advance supply-side structural reform to improve the quality and efficiency of the supply system.',
        'source_url': 'https://www.ndrc.gov.cn/'
    },
    {
        'word': '高质量发展',
        'definition': 'High-quality development',
        'example': '必须坚持高质量发展，实现经济质的有效提升和量的合理增长。',
        'example_en': 'We must pursue high-quality development to achieve effective improvement in economic quality and reasonable growth in quantity.',
        'source_url': 'https://www.xinhuanet.com/politics/2018-03-08/c_1122510045.htm'
    },
    {
        'word': '六稳六保',
        'definition': 'Six Stability measures and Six Security guarantees',
        'example': '全面落实六稳六保工作，确保经济平稳运行。',
        'example_en': 'Fully implement the Six Stability and Six Security work to ensure stable economic operation.',
        'source_url': 'https://www.gov.cn/xinwen/2020-04/20/content_5504963.htm'
    },
    {
        'word': '双循环新发展格局',
        'definition': 'New development pattern featuring dual circulation',
        'example': '加快构建以国内大循环为主体、国内国际双循环相互促进的新发展格局。',
        'example_en': 'Accelerate the construction of a new development pattern featuring dual circulation.',
        'source_url': 'https://www.xinhuanet.com/2020-05-14/c_1125984219.htm'
    },
    {
        'word': '碳达峰碳中和',
        'definition': 'Carbon peak and carbon neutrality',
        'example': '力争2030年前实现碳达峰、2060年前实现碳中和。',
        'example_en': 'Strive to achieve carbon peak by 2030 and carbon neutrality by 2060.',
        'source_url': 'https://www.mee.gov.cn/'
    },
    {
        'word': '共同富裕',
        'definition': 'Common prosperity',
        'example': '扎实推进共同富裕，完善收入分配制度。',
        'example_en': 'Solidly promote common prosperity and improve the income distribution system.',
        'source_url': 'https://www.xinhuanet.com/politics/2021-08-18/c_1127770606.htm'
    },
    {
        'word': '乡村振兴',
        'definition': 'Rural revitalization',
        'example': '全面推进乡村振兴，加快农业农村现代化。',
        'example_en': 'Comprehensively promote rural revitalization and accelerate agricultural and rural modernization.',
        'source_url': 'https://www.moa.gov.cn/'
    },
    {
        'word': '区域协调发展',
        'definition': 'Coordinated regional development',
        'example': '深入实施区域协调发展战略，促进区域优势互补。',
        'example_en': 'Implement the coordinated regional development strategy to promote complementary regional advantages.',
        'source_url': 'https://www.ndrc.gov.cn/'
    },
    {
        'word': '总体国家安全观',
        'definition': 'Holonomic approach to national security',
        'example': '坚持总体国家安全观，有效防范化解各类风险。',
        'example_en': 'Adhere to the holistic approach to national security and effectively prevent and resolve various risks.',
        'source_url': 'https://www.mod.gov.cn/'
    },
    {
        'word': '全过程人民民主',
        'definition': 'Whole-process people\'s democracy',
        'example': '发展全过程人民民主，保障人民当家作主。',
        'example_en': 'Develop whole-process people\'s democracy to ensure the people are the masters of the country.',
        'source_url': 'https://www.npc.gov.cn/'
    },
    {
        'word': '人类命运共同体',
        'definition': 'Community of shared future for mankind',
        'example': '推动构建人类命运共同体，建设更加美好的世界。',
        'example_en': 'Promote the building of a community of shared future for mankind to build a better world.',
        'source_url': 'https://www.fmprc.gov.cn/'
    },
    {
        'word': '互利共赢',
        'definition': 'Mutual benefit and win-win cooperation',
        'example': '坚持互利共赢的开放战略，推动贸易和投资自由化便利化。',
        'example_en': 'Adhere to the win-win opening-up strategy and promote trade and investment liberalization and facilitation.',
        'source_url': 'https://www.mofcom.gov.cn/'
    },
    {
        'word': '一带一路',
        'definition': 'Belt and Road Initiative',
        'example': '高质量共建一带一路，打造国际合作新平台。',
        'example_en': 'Build high-quality Belt and Road cooperation to create a new platform for international cooperation.',
        'source_url': 'https://www.yidaiyilu.gov.cn/'
    },
    {
        'word': '创新驱动发展战略',
        'definition': 'Innovation-driven development strategy',
        'example': '实施创新驱动发展战略，加快建设科技强国。',
        'example_en': 'Implement the innovation-driven development strategy to accelerate the building of a strong technological country.',
        'source_url': 'https://www.most.gov.cn/'
    },
    {
        'word': '制造强国',
        'definition': 'Manufacturing powerhouse / Manufacturing strength',
        'example': '加快建设制造强国，推动制造业高端化、智能化、绿色化发展。',
        'example_en': 'Accelerate the building of a manufacturing powerhouse and promote high-end, intelligent, and green manufacturing development.',
        'source_url': 'https://www.miit.gov.cn/'
    }
]

import random
from datetime import datetime

def get_daily_practice():
    """获取每日练习"""
    today = datetime.now()
    # 用日期作为种子，保证每天的题目相同
    seed = today.year * 10000 + today.month * 100 + today.day
    random.seed(seed)

    ec = random.choice(EC_QUESTIONS)
    ce = random.choice(CE_QUESTIONS)

    # 每天10个词汇
    random.shuffle(VOCABULARY)
    vocab = VOCABULARY[:10]

    return {
        'ec': ec,
        'ce': ce,
        'vocab': vocab,
        'date': today.strftime('%Y年%m月%d日')
    }

def get_weekly_mock_questions():
    """获取每周模拟考试题"""
    random.seed(datetime.now().isocalendar()[1])  # 按周编号
    return {
        'ec1': random.choice(EC_QUESTIONS),
        'ec2': random.choice(EC_QUESTIONS),
        'ce1': random.choice(CE_QUESTIONS),
        'ce2': random.choice(CE_QUESTIONS)
    }
