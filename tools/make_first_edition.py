import json
def L(en,zh): return {"en":en,"zh":zh}
D="2026-12-24"
S={
"mos":("Moody's via DatacenterDynamics","https://datacenterdynamics.com/en/news/moodys-hyperscaler-capex-forecasts-marked-up-by-85bn-to-close-in-on-1trn-by-2027/","2026"),
"yf_capex":("Yahoo Finance","https://finance.yahoo.com/markets/article/magnificent-7-earnings-rush-reveals-ai-spending-surge-with-hyperscaler-capex-set-to-reach-725-billion-in-2026-224901707.html","2026"),
"gev":("DatacenterDynamics","https://www.datacenterdynamics.com/en/news/ge-vernova-order-backlog-hits-197bn-as-data-center-demand-drives-gas-turbine-sales/","2026-11-02"),
"w247p":("24/7 Wall St","https://247wallst.com/investing/2026/12/21/ai-power-stocks-are-roaring-back-ge-vernova-is-still-30-off-its-high/","2026-12-21"),
"fwp":("FourWeekMBA","https://fourweekmba.com/ai-median-ai-power-stock-down-20-in-2026-chips-down-5-3/","2026-12-04"),
"fw28":("FourWeekMBA","https://fourweekmba.com/ai-28-ai-stocks-ranked-for-2026-dell-172-oracle-down-49/","2026-12-10"),
"neo":("24/7 Wall St","https://247wallst.com/investing/2026/12/11/coreweave-nebius-and-iren-which-ai-cloud-stock-is-most-vulnerable-to-the-financing-crunch/","2026-12-11"),
"neo2":("Stocktwits","https://stocktwits.com/news-articles/markets/equity/neocloud-stocks-emerge-from-bloodbath-in-december-have-ai-cloud-fears-eased/cN54ponR9rl","2026-12-04"),
"epoch":("Epoch AI","https://epoch.ai/graphs/largest-ai-data-centers-by-power-capacity","2026-12-22"),
"iea":("IEA via Euronews","https://www.euronews.com/2026/11/19/data-centre-energy-consumption-could-double-by-2030-straining-grids-iea-warns","2026-11-19"),
"vrt":("Motley Fool","https://fool.com/investing/2026/11/03/microsoft-and-oracle-cant-cool-ai-data-centers-wit","2026-11-03"),
"opt":("Yahoo Finance","https://finance.yahoo.com/news/optics-stock-dominated-2026-applied-190755501.html","2026-05-12"),
"mem":("IEEE Spectrum","https://spectrum.ieee.org/dram-shortage","2026-02-10"),
"pay":("Payload","https://payloadspace.com/2026-wrapped-orbital-data-centers/","2026-12-21"),
"ans":("American Nuclear Society","https://www.ans.org/news/2026-01-12/article-7666/meta-strikes-deals-with-vistra-oklo-terrapower/","2026-01-12"),
"nv":("stockanalysis.com","https://stockanalysis.com/news/nvidia-closes-below-pre-huang-return-price/","2026-12-15"),
"tip":("TipRanks","https://www.tipranks.com/news/ai-power-stocks-rally-hard-as-jensen-huangs-nvidia-return-sparks-energy-rally","2026-11-23"),
"im":("Insider Monkey","https://www.insidermonkey.com/blog/10-best-performing-data-center-stocks-so-far-in-2026-1766268/","2026-08-19"),
"rklb":("Stocktwits","https://stocktwits.com/news-articles/markets/equity/rocket-lab-stock-are-gigawatt-space-solar-arrays-enough-to-offset-neutron-jitters/cZTcOhjRIRw","2026-03-05"),
"space4":("Motley Fool","https://www.fool.com/investing/2026/06/19/4-ai-space-stocks-to-load-up-on-while-spacex-gets/","2026-06-19"),
"dcf":("Data Center Frontier","https://www.datacenterfrontier.com/machine-learning/article/55357689/vertivs-ai-infrastructure-surge-record-orders-liquid-cooling-expansion-and-grid-scale-power-reshape-data-center-growth","2026-02-16"),
}
def src(k): n,u,d=S[k]; return {"src":n,"url":u,"date":d}

sectors=[
("demand",68,"Steady",L("Hyperscalers keep raising 2026 capex (about $785B for the group) and Alphabet says 2027 rises significantly, but their shares lag: Microsoft, Alphabet and Oracle are down for 2026.","超大规模云厂商不断上调2026年资本开支（合计约7,850亿美元），Alphabet称2027年还会显著增加；但股价落后：微软、Alphabet和甲骨文2026年均下跌。"),
 [L("Capex nearing $1 trillion in 2027 (Moody's)","2027年资本开支接近1万亿美元（穆迪）"),L("Huge contract backlogs: Microsoft RPO $677B, Oracle $664B","巨额合同储备：微软RPO 6,770亿美元，甲骨文6,640亿美元")],
 [L("Investors question returns on spending; Oracle down about 49% in 2026","投资者质疑投入回报；甲骨文2026年下跌约49%"),L("Higher component prices eat into budgets","零部件涨价挤占预算")],
 L("Power and chips, not money, limit how fast they can build","限制建设速度的是电力和芯片，而不是资金")),
("compute",66,"Steady",L("A split year: AMD (+95%) and Marvell (+76%) surged while Nvidia fell about 32% amid a CEO crisis, a board probe and paused China shipments.","分化的一年：AMD（+95%）和Marvell（+76%）大涨，英伟达在CEO风波、董事会调查和暂停部分对华出货中下跌约32%。"),
 [L("Custom chips and second-source GPUs gaining share","定制芯片和第二供应商GPU份额上升"),L("Hyperscaler capex still rising","云厂商资本开支仍在增长")],
 [L("US export rules and chip-diversion probes","美国出口管制和芯片转运调查"),L("Nvidia leadership and legal overhang","英伟达管理层与法律不确定性")],
 L("Advanced packaging and HBM supply","先进封装与HBM供应")),
("memory",86,"Heating",L("The hottest layer of 2026: HBM pulls capacity from ordinary DRAM, prices jumped, and Micron is up about 158% this year. New fabs arrive from 2027 to 2030.","2026年最热的一环：HBM挤占普通DRAM产能，价格大涨，美光今年上涨约158%。新晶圆厂要到2027至2030年陆续投产。"),
 [L("HBM market seen growing from $35B (2025) to $100B (2028), per Micron","美光预计HBM市场从350亿美元（2025）增至1,000亿美元（2028）"),L("Shortage across DRAM, NAND and HDD","DRAM、NAND和硬盘全面短缺")],
 [L("Memory is cyclical: new supply could meet an AI slowdown","存储具周期性：新产能可能撞上AI放缓"),L("Higher memory prices squeeze PC and phone makers","存储涨价挤压PC和手机厂商")],
 L("New fab capacity, about $15B+ per fab","新增晶圆产能，每座厂150亿美元以上")),
("network",82,"Heating",L("Optics is the bandwidth bottleneck of AI clusters. Lumentum, Coherent and Applied Optoelectronics were among the year's biggest winners; Arista is up about 46%.","光通信是AI集群的带宽瓶颈。Lumentum、Coherent和Applied Optoelectronics是全年最大赢家之一；Arista上涨约46%。"),
 [L("800G/1.6T optics and optical circuit switches","800G/1.6T光模块与光路交换机"),L("Nvidia invested $2B in Coherent","英伟达向Coherent投资20亿美元")],
 [L("Very high valuations after big run-ups","大涨后估值很高"),L("Supply limits on lasers could cap shipments","激光器供应限制可能压制出货")],
 L("Laser and optical component capacity","激光器与光器件产能")),
("power",70,"Heating",L("Power names fell hard in 2026 (median about -20% to 4 Dec) but rallied in December: GE Vernova +19% and Constellation +21% in the week to 19 Dec, as turbine backlogs and nuclear deals keep growing.","电力股2026年大跌（截至12月4日中位数约-20%），但12月反弹：截至12月19日当周GE Vernova涨19%、Constellation涨21%，燃气轮机订单和核电协议持续增长。"),
 [L("GE Vernova backlog $197B, gas pricing per kW up almost 50% vs 2025","GE Vernova储备订单1,970亿美元，每千瓦燃机价格较2025年高近50%"),L("Hyperscaler nuclear deals: Meta up to 6.6 GW, Constellation 3,590 MW","云厂商核电协议：Meta最多6.6吉瓦，Constellation 3,590兆瓦")],
 [L("PJM warns of possible outages from summer 2027","PJM警告2027年夏季起可能限电"),L("Small-reactor makers years from revenue (Oklo -72%)","小型反应堆公司离营收还很远（Oklo -72%）")],
 L("Gas turbines booked into the 2030s","燃气轮机订单已排到2030年代")),
("grid",74,"Steady",L("The grid is the slowest part of the chain. The IEA says the world needs about 26 million km of new lines by 2035, and copper, transformers and cables are already short.","电网是整条链中最慢的一环。国际能源署称到2035年全球需新增约2,600万公里线路，铜、变压器和电缆已经短缺。"),
 [L("Grid spending seen up 75% over the next decade (IEA)","未来十年电网投资预计增长75%（国际能源署）"),L("GE Vernova buying Trench (high-voltage gear) for about $9B","GE Vernova以约90亿美元收购高压设备商Trench")],
 [L("Permits and local backlash slow projects","审批和地方反对拖慢项目"),L("Utilities' rate cases cap spending speed","电价审批限制投资速度")],
 L("Transformers and switchgear lead times","变压器和开关柜交付周期")),
("datacenter",58,"Cooling",L("Building AI campuses is booming (Colossus 2 at 1.2 GW), but neoclouds burn cash: CoreWeave, Nebius and IREN spent $21.6B in one quarter on $4.9B of revenue, and funding worries hit their shares.","AI园区建设火热（Colossus 2达1.2吉瓦），但新型云厂商烧钱严重：CoreWeave、Nebius和IREN一个季度营收49亿美元却投入216亿美元，融资担忧拖累股价。"),
 [L("Campuses heading to 2 GW+ (Microsoft Fairwater Wisconsin, Meta Hyperion)","园区迈向2吉瓦以上（微软Fairwater威斯康星、Meta Hyperion）"),L("Dell up about 172% on AI servers","戴尔因AI服务器上涨约172%")],
 [L("Financing crunch: Nscale paused a campus despite Anthropic deals","融资紧张：Nscale尽管有Anthropic合同仍暂停园区建设"),L("Rising interest costs","利息成本上升")],
 L("Power hookups and project financing","电力接入与项目融资")),
("cooling",80,"Heating",L("AI racks draw 8-10x the power of normal racks, so liquid cooling is now standard. Vertiv's Q3 revenue rose 61% and it raised 2026 guidance to $14.65B.","AI机柜功耗是普通机柜的8-10倍，液冷已成标配。Vertiv第三季度营收增长61%，并将2026年指引上调至146.5亿美元。"),
 [L("Cooling market seen growing from $18B to $141B by 2036","冷却市场预计从180亿美元增至2036年的1,410亿美元"),L("Vertiv doubling chilled-water capacity by end-2026","Vertiv到2026年底将冷水机组产能翻倍")],
 [L("New entrants and price competition","新进入者与价格竞争"),L("Lumpy orders; Vertiv stopped quarterly order reporting","订单波动；Vertiv停止披露季度订单")],
 L("Chiller and coolant-distribution capacity","冷水机组与冷却液分配单元产能")),
("space",72,"Heating",L("Orbital compute moved from slides to demos in 2026: Google's Suncatcher prototype reached orbit, Starcloud ran military workloads, and SpaceX plans its first Starmind compute satellites in 2027.","2026年轨道算力从概念走向演示：谷歌Suncatcher原型入轨，Starcloud运行军事任务，SpaceX计划2027年发射首批Starmind算力卫星。"),
 [L("SpaceX IPO raised $75B; FCC approved its 1M-satellite Starmind plan","SpaceX上市募资750亿美元；FCC批准其百万颗卫星的Starmind计划"),L("Rocket Lab making silicon solar arrays for gigawatt-scale space data centers","Rocket Lab生产用于吉瓦级太空数据中心的硅太阳能阵列")],
 [L("Launch cost must fall to about $200/kg (Google), likely mid-2030s","发射成本需降至约200美元/公斤（谷歌），可能要到2030年代中期"),L("Cooling and radiation in orbit are unsolved at scale","太空散热和辐射问题尚未大规模解决")],
 L("Launch cost per kg","每公斤发射成本")),
]
names={"demand":L("AI demand: clouds & labs","AI需求：云厂商与模型公司"),"compute":L("AI chips & foundry","AI芯片与晶圆代工"),"memory":L("Memory & storage","存储芯片"),"network":L("Networking & optics","网络与光通信"),"power":L("Power generation","发电"),"grid":L("Grid & electrical","电网与电气设备"),"datacenter":L("Data centers & neoclouds","数据中心与新型云"),"cooling":L("Cooling","冷却散热"),"space":L("Space power & orbital compute","太空能源与轨道算力")}
SEC=[{"id":i,"name":names[i],"momentum":m,"trend":t,"view":True,"summary":s,"drivers":d,"risks":r,"bottleneck":b} for i,m,t,s,d,r,b in sectors]

C=[]
def co(t,name,sec,role,stance,score,ytd,ytd_k,fact,k=None,view=False):
    x={"t":t,"name":name,"sector":sec,"role":role,"stance":stance,"score":score,"fact":fact,"fact_view":view}
    if ytd is not None: x["ytd"]=ytd; x["ytd_src"]=src(ytd_k)
    if k: x.update(src(k))
    C.append(x)
R=L
# demand
co("MSFT","Microsoft","demand",R("Cloud + OpenAI partner","云服务与OpenAI合作方"),"Leader",74,-7.2,"fw28",R("Commercial RPO $677B (+73%); 2026 capex about $190B","商业剩余履约义务6,770亿美元（+73%）；2026年资本开支约1,900亿美元"),"vrt")
co("GOOGL","Alphabet","demand",R("Cloud, TPUs, Project Suncatcher","云服务、TPU、Suncatcher项目"),"Leader",76,-12.5,"fw28",R("2026 capex $180-190B; says 2027 capex rises significantly","2026年资本开支1,800-1,900亿美元；称2027年将显著增加"),"yf_capex")
co("AMZN","Amazon","demand",R("AWS + Anthropic partner","AWS与Anthropic合作方"),"Leader",78,9.0,"fw28",R("2026 capex approaching $200B; New Carlisle campus with Anthropic at 1,037 MW","2026年资本开支接近2,000亿美元；与Anthropic的New Carlisle园区达1,037兆瓦"),"yf_capex")
co("META","Meta","demand",R("Model lab + giant campuses","模型研发与超大园区"),"Leader",72,-1.6,"fw28",R("2026 capex $125-145B; nuclear deals could finance up to 6.6 GW","2026年资本开支1,250-1,450亿美元；核电协议最多可支持6.6吉瓦"),"yf_capex")
co("ORCL","Oracle","demand",R("AI cloud for OpenAI and others","为OpenAI等提供AI云"),"Risk",55,-49.3,"fw28",R("RPO $664B but capex $90-95B this fiscal year; stock down about 49% in 2026","剩余履约义务6,640亿美元，但本财年资本开支900-950亿美元；股价2026年跌约49%"),"vrt")
# compute
co("NVDA","Nvidia","compute",R("GPU leader","GPU龙头"),"Watch",68,-31.9,"fw28",R("Closed $123.62 on 15 Dec, lowest since May 2025; board probing CEO matter; paused some China shipments; median analyst target $230","12月15日收于123.62美元，为2025年5月以来最低；董事会调查CEO事件；暂停部分对华出货；分析师目标价中位数230美元"),"nv")
co("AMD","AMD","compute",R("No. 2 AI GPU, CPUs","第二大AI GPU与CPU"),"Growing",82,94.9,"fw28",R("Up about 95% in 2026 to 10 Dec","2026年截至12月10日上涨约95%"),"fw28")
co("AVGO","Broadcom","compute",R("Custom AI chips (ASICs), networking","定制AI芯片与网络芯片"),"Leader",72,-5.5,"fw28",R("Down about 5% in 2026 to 10 Dec","2026年截至12月10日下跌约5%"),"fw28")
co("TSM","TSMC","compute",R("Makes nearly all AI chips","几乎所有AI芯片的代工厂"),"Leader",76,7.4,"fw28",R("Up about 7% in 2026 to 10 Dec","2026年截至12月10日上涨约7%"),"fw28")
co("MRVL","Marvell","compute",R("Custom chips, optical DSPs","定制芯片与光DSP"),"Growing",80,76.0,"fw28",R("Up about 76% in 2026 to 10 Dec","2026年截至12月10日上涨约76%"),"fw28")
co("INTC","Intel","compute",R("CPUs, foundry, packaging","CPU、代工与封装"),"Growing",70,47.7,"fw28",R("Up about 48% in 2026 to 10 Dec","2026年截至12月10日上涨约48%"),"fw28")
co("ARM","Arm","compute",R("CPU designs for AI servers","AI服务器CPU架构"),"Growing",68,43.0,"fw28",R("Up about 43% in 2026 to 10 Dec","2026年截至12月10日上涨约43%"),"fw28")
co("ASML","ASML","compute",R("Lithography machines","光刻机"),"Leader",70,19.3,"fw28",R("Up about 19% in 2026 to 10 Dec","2026年截至12月10日上涨约19%"),"fw28")
# memory
co("MU","Micron","memory",R("HBM, DRAM, NAND","HBM、DRAM、NAND"),"Leader",90,158.3,"fw28",R("Up about 158% in 2026; expects HBM market to reach $100B by 2028","2026年上涨约158%；预计HBM市场2028年达1,000亿美元"),"mem")
co("000660.KS","SK Hynix","memory",R("No. 1 DRAM and HBM supplier","DRAM与HBM头号供应商"),"Leader",88,None,None,R("Ranked ahead of Samsung and Micron in DRAM; new Cheongju fab 2027, Indiana by end-2028","DRAM排名领先三星和美光；清州新厂2027年、印第安纳厂2028年底投产"),"mem")
co("005930.KS","Samsung","memory",R("DRAM, HBM, foundry","DRAM、HBM与代工"),"Growing",74,None,None,R("Pyeongtaek memory plant due 2028","平泽存储工厂2028年投产"),"mem")
co("WDC","Western Digital","memory",R("Hard drives for AI data","AI数据硬盘"),"Growing",76,None,None,R("Top of Insider Monkey's 2026 best data-center stocks list (updated 19 Aug)","位列Insider Monkey 2026年最佳数据中心股榜首（8月19日更新）"),"im")
co("SNDK","SanDisk","memory",R("NAND flash for AI storage","AI存储用NAND闪存"),"Potential boom",74,None,None,R("NAND is part of the 2026 memory shortage (view: pricing power while it lasts)","NAND属于2026年存储短缺的一部分（观点：短缺期间具备定价权）"),None,True)
# network
co("ANET","Arista","network",R("AI data-center switches","AI数据中心交换机"),"Leader",80,46.4,"fw28",R("Up about 46% in 2026 to 10 Dec","2026年截至12月10日上涨约46%"),"fw28")
co("LITE","Lumentum","network",R("Lasers, optical circuit switches","激光器与光路交换机"),"Growing",86,None,None,R("Fiscal Q2 revenue $665.5M (+66%); optical circuit switch backlog over $400M; up 166% YTD by 12 May","财年第二季度营收6.655亿美元（+66%）；光路交换机储备超4亿美元；截至5月12日年内涨166%"),"opt")
co("COHR","Coherent","network",R("Optical transceivers","光模块"),"Growing",80,None,None,R("Fiscal Q3 revenue $1.806B (+21%); $2B investment from Nvidia","财年第三季度营收18.06亿美元（+21%）；获英伟达20亿美元投资"),"opt")
co("AAOI","Applied Optoelectronics","network",R("Data-center transceivers","数据中心光模块"),"Potential boom",78,None,None,R("Q1 revenue $151M (+51%); up 441% YTD by 12 May; full year could top $1B","第一季度营收1.51亿美元（+51%）；截至5月12日年内涨441%；全年营收或超10亿美元"),"opt")
co("CIEN","Ciena","network",R("Optical networking between data centers","数据中心间光网络"),"Growing",66,0.6,"fw28",R("Roughly flat in 2026 to 10 Dec after a strong first half","上半年强势后，2026年截至12月10日基本持平"),"fw28")
co("CRDO","Credo","network",R("Copper and optical connectivity chips","铜缆与光互连芯片"),"Potential boom",74,None,None,R("Short-reach links inside AI racks (view)","AI机柜内短距离互连（观点）"),None,True)
co("ALAB","Astera Labs","network",R("PCIe/CXL connectivity chips","PCIe/CXL互连芯片"),"Potential boom",72,None,None,R("Connectivity inside AI servers (view)","AI服务器内部互连（观点）"),None,True)
# power
co("GEV","GE Vernova","power",R("Gas turbines, grid gear","燃气轮机与电网设备"),"Leader",88,25.1,"w247p",R("Backlog $197B, expects over $200B in Q4; Q3 orders +96% to $29B","储备订单1,970亿美元，预计第四季度超2,000亿；第三季度订单增96%至290亿美元"),"w247p")
co("CEG","Constellation Energy","power",R("Largest US nuclear fleet","美国最大核电机组运营商"),"Leader",76,-29.8,"fwp",R("3,590 MW hyperscaler deal; up 21% in the week to 19 Dec","与云厂商签订3,590兆瓦协议；截至12月19日当周上涨21%"),"w247p")
co("VST","Vistra","power",R("Gas + nuclear generator","燃气与核电发电商"),"Growing",72,-20.0,"fwp",R("433 MW of nuclear uprates for Meta (early 2030s)","为Meta提供433兆瓦核电增容（2030年代初）"),"ans")
co("TLN","Talen Energy","power",R("Nuclear and gas, PJM","PJM区域核电与燃气"),"Growing",74,1.6,"fwp",R("Only 8.2% below its record as of 19 Dec","截至12月19日距历史高点仅8.2%"),"w247p")
co("NRG","NRG Energy","power",R("Texas and East power","德州与东部电力"),"Watch",64,None,None,R("Up 10.7% in the week to 19 Dec","截至12月19日当周上涨10.7%"),"w247p")
co("BE","Bloom Energy","power",R("On-site fuel cells for data centers","数据中心现场燃料电池"),"Potential boom",80,None,None,R("Up 21% in the week to 19 Dec, still 38.5% below record","截至12月19日当周上涨21%，仍低于历史高点38.5%"),"w247p")
co("OKLO","Oklo","power",R("Small fast reactors","小型快堆"),"Potential boom",58,-72.5,"fwp",R("Up to 1.2 GW campus for Meta in Pike County, Ohio, online as early as 2030","为Meta在俄亥俄州派克县建设最多1.2吉瓦园区，最早2030年投运"),"ans")
co("TerraPower","TerraPower (private)","power",R("Natrium sodium reactors","Natrium钠冷堆"),"Potential boom",70,None,None,R("Meta deal for up to 8 Natrium units: 2.8 GW plus 1.2 GW storage","Meta协议最多8台Natrium机组：2.8吉瓦发电加1.2吉瓦储能"),"ans")
# grid
co("ETN","Eaton","grid",R("Switchgear, UPS, power distribution","开关柜、UPS与配电"),"Leader",78,None,None,R("Supplies the electrical room of AI data centers (view)","为AI数据中心提供电气设备（观点）"),None,True)
co("PWR","Quanta Services","grid",R("Builds transmission lines and substations","建设输电线路与变电站"),"Growing",80,None,None,R("Direct beneficiary of the IEA's 26M km grid build-out need (view)","直接受益于国际能源署所说的2,600万公里电网建设需求（观点）"),None,True)
co("ENR.DE","Siemens Energy","grid",R("Turbines, transformers, HVDC","燃机、变压器与直流输电"),"Growing",76,None,None,R("Transformers are short worldwide (IEA); key supplier (view)","全球变压器短缺（国际能源署）；关键供应商（观点）"),None,True)
co("SU.PA","Schneider Electric","grid",R("Electrical gear and cooling","电气设备与冷却"),"Leader",74,None,None,R("Covers both power distribution and liquid cooling (view)","同时覆盖配电与液冷（观点）"),None,True)
co("CMI","Cummins","grid",R("Backup generators","备用发电机"),"Growing",70,None,None,R("On Insider Monkey's 2026 best data-center stocks list (updated 19 Aug)","入选Insider Monkey 2026年最佳数据中心股（8月19日更新）"),"im")
co("POWI","Power Integrations","grid",R("Power-conversion chips","电源转换芯片"),"Watch",62,None,None,R("On Insider Monkey's 2026 best data-center stocks list (updated 19 Aug)","入选Insider Monkey 2026年最佳数据中心股（8月19日更新）"),"im")
# datacenter
co("DELL","Dell","datacenter",R("AI servers and racks","AI服务器与机柜"),"Leader",84,171.8,"fw28",R("Up about 172% in 2026 to 10 Dec, the best of 28 AI stocks tracked","2026年截至12月10日上涨约172%，在28只AI股中居首"),"fw28")
co("CRWV","CoreWeave","datacenter",R("Largest neocloud (GPU cloud)","最大新型GPU云"),"Risk",62,-36.7,"fw28",R("Q3 revenue $3.66B (+168%), backlog about $132.5B, but free cash flow -$7.47B","第三季度营收36.6亿美元（+168%），储备约1,325亿美元，但自由现金流-74.7亿美元"),"neo")
co("NBIS","Nebius","datacenter",R("Neocloud, Europe and US","欧美新型云"),"Growing",78,37.0,"neo2",R("Q3 revenue $980.8M (+571%); guides 2027 revenue $12-13B","第三季度营收9.808亿美元（+571%）；2027年营收指引120-130亿美元"),"neo")
co("IREN","IREN","datacenter",R("Ex-bitcoin miner turned AI cloud","比特币矿企转型AI云"),"Risk",50,-57.0,"neo2",R("About 40% of remaining fiscal 2027 capex not yet funded","剩余2027财年资本开支约40%尚未落实资金"),"neo")
co("EQIX","Equinix","datacenter",R("Largest data-center REIT","最大数据中心REIT"),"Leader",66,None,None,R("On Insider Monkey's 2026 best data-center stocks list (updated 19 Aug)","入选Insider Monkey 2026年最佳数据中心股（8月19日更新）"),"im")
co("DLR","Digital Realty","datacenter",R("Data-center REIT","数据中心REIT"),"Growing",64,None,None,R("On Insider Monkey's 2026 best data-center stocks list (updated 19 Aug)","入选Insider Monkey 2026年最佳数据中心股（8月19日更新）"),"im")
co("SMCI","Supermicro","datacenter",R("AI servers","AI服务器"),"Watch",52,-21.6,"fw28",R("Down about 22% in 2026 to 10 Dec","2026年截至12月10日下跌约22%"),"fw28")
# cooling
co("VRT","Vertiv","cooling",R("Liquid cooling + power for AI racks","AI机柜液冷与电源"),"Leader",90,None,None,R("Q3 revenue $4.3B (+61%), organic orders +100%, 2026 guide raised to $14.65B","第三季度营收43亿美元（+61%），有机订单+100%，2026年指引上调至146.5亿美元"),"vrt")
co("MOD","Modine","cooling",R("Chillers and data-center cooling","冷水机组与数据中心冷却"),"Growing",74,None,None,R("Pure-play cooling maker with a fast-growing data-center unit (view)","专注冷却，数据中心业务快速增长（观点）"),None,True)
co("NVT","nVent","cooling",R("Liquid-cooling racks and CDUs","液冷机柜与冷却液分配单元"),"Potential boom",72,None,None,R("Modular liquid-cooling systems for AI racks (view)","面向AI机柜的模块化液冷系统（观点）"),None,True)
co("TT","Trane Technologies","cooling",R("Chillers, HVAC","冷水机组与暖通"),"Growing",68,None,None,R("Large chiller supplier to data centers (view)","数据中心大型冷水机组供应商（观点）"),None,True)
co("JCI","Johnson Controls","cooling",R("Chillers, building systems","冷水机组与楼宇系统"),"Watch",64,None,None,R("Data-center chillers are a growing share (view)","数据中心冷水机组占比上升（观点）"),None,True)
# space
co("SPCX","SpaceX","space",R("Launch + Starmind orbital compute","发射与Starmind轨道算力"),"Potential boom",76,None,None,R("June IPO raised $75B; FCC approved 1M-satellite Starmind; first satellites 2027 with Nvidia's Kyber Galaxy rack","6月上市募资750亿美元；FCC批准百万颗Starmind卫星；首批2027年发射，搭载英伟达Kyber Galaxy机架"),"pay")
co("RKLB","Rocket Lab","space",R("Rockets + space solar arrays","火箭与太空太阳能阵列"),"Potential boom",74,None,None,R("Silicon solar arrays for gigawatt-scale space data centers; market cap $28.7B (20 Nov)","用于吉瓦级太空数据中心的硅太阳能阵列；市值287亿美元（11月20日）"),"space4")
co("PL","Planet Labs","space",R("Satellite builder, imagery","卫星制造与遥感"),"Growing",66,None,None,R("Building satellites for Google's 2027 Suncatcher laser-link test","为谷歌2027年Suncatcher激光链路测试制造卫星"),"pay")
co("RDW","Redwire","space",R("Space solar arrays","太空太阳能阵列"),"Watch",52,None,None,R("Solar arrays for a classified national security mission with Moog","与Moog合作为机密国家安全任务提供太阳能阵列"),"space4")
co("Starcloud","Starcloud (private)","space",R("Orbital data centers with Nvidia GPUs","搭载英伟达GPU的轨道数据中心"),"Potential boom",72,None,None,R("Raised $250M at $2.3B in August with Nvidia; Starcloud-2 (8 kW) launches early 2027","8月在英伟达参与下以23亿美元估值融资2.5亿美元；Starcloud-2（8千瓦）2027年初发射"),"pay")
co("Cowboy Space","Cowboy Space (private)","space",R("Space power beaming + compute","太空无线输电与算力"),"Potential boom",64,None,None,R("Raised $275M at $2B; beamed power to the ground in a 2026 demo","以20亿美元估值融资2.75亿美元；2026年演示向地面输电"),"pay")

news=[
("power","2026-12-21",R("AI power stocks roar back","AI电力股强势反弹"),R("GE Vernova rose 19.4% in the week to 19 Dec and Constellation 21.1%, helped by a report that Anthropic is seeking about $17B of debt for AI chips. GE Vernova is still about 30% below its record.","截至12月19日当周GE Vernova上涨19.4%、Constellation上涨21.1%，受Anthropic拟借约170亿美元购买AI芯片的报道推动。GE Vernova仍低于历史高点约30%。"),"w247p"),
("power","2026-11-02",R("GE Vernova backlog hits $197B","GE Vernova储备订单达1,970亿美元"),R("Orders rose 96%; about 20% of its gas customers are data centers. Gas pricing per kW for 2026 is almost 50% above 2025, and it expects at least 130 GW under contract by year-end.","订单增长96%；约20%的燃气客户是数据中心。2026年每千瓦燃机价格比2025年高近50%，预计年底签约量至少130吉瓦。"),"gev"),
("power","2026-11-23",R("Nvidia CEO's return lifts power names","英伟达CEO回归带动电力股"),R("Nvidia's board brought Jensen Huang back after an 11-day exit. Nvidia jumped over 30%, Bloom Energy 22%, GE Vernova 9.1% and Vistra 8.3% that day.","英伟达董事会在黄仁勋离任11天后让其回归。当天英伟达涨超30%，Bloom Energy涨22%，GE Vernova涨9.1%，Vistra涨8.3%。"),"tip"),
("compute","2026-12-15",R("Nvidia falls to a 19-month low","英伟达跌至19个月低点"),R("Shares closed at $123.62, below the price before Huang's return. The board is investigating whether his relationship with a former executive of a firm under US chip-diversion investigation broke law or policy. 52 of 64 analysts still rate it buy.","股价收于123.62美元，低于黄仁勋回归前水平。董事会正调查其与一家涉嫌芯片转运公司前高管的关系是否违法或违规。64位分析师中仍有52位给予买入评级。"),"nv"),
("compute","2026-12-10",R("AI stocks split in 2026","2026年AI股票严重分化"),R("Of 28 AI stocks, Dell (+172%), Micron (+158%) and AMD (+95%) led, while Oracle (-49%), CoreWeave (-37%) and Nvidia (-32%) lagged.","在28只AI股票中，戴尔（+172%）、美光（+158%）和AMD（+95%）领涨，甲骨文（-49%）、CoreWeave（-37%）和英伟达（-32%）落后。"),"fw28"),
("datacenter","2026-12-11",R("Neocloud financing crunch","新型云厂商融资紧张"),R("CoreWeave, Nebius and IREN spent $21.6B on capex in the September quarter against $4.9B of revenue. Nscale paused its West Virginia campus for lack of binding financing despite Anthropic agreements worth up to $44.6B.","CoreWeave、Nebius和IREN九月季度资本开支216亿美元，营收仅49亿美元。Nscale虽有价值最高446亿美元的Anthropic协议，但因缺乏有约束力的融资暂停西弗吉尼亚园区。"),"neo"),
("datacenter","2026-12-04",R("Neoclouds bounce in early December","新型云股票12月初反弹"),R("CoreWeave rose about 24% in a week after pricing a $4.3B investment-grade loan tied to a Meta contract; Nebius rose 28% and won Snowflake as a customer.","CoreWeave在完成与Meta合同挂钩的43亿美元投资级贷款后一周上涨约24%；Nebius上涨28%并赢得Snowflake客户。"),"neo2"),
("datacenter","2026-12-22",R("Colossus 2 is the largest AI campus","Colossus 2成为最大AI园区"),R("Epoch AI lists Colossus 2 at 1,246 MW today, then Anthropic-Amazon New Carlisle (1,037 MW), Meta Prometheus (833 MW) and Stargate Abilene (824 MW). Microsoft Fairwater Wisconsin is planned at 2.35 GW by 2030.","Epoch AI列出Colossus 2目前1,246兆瓦，其次是Anthropic-亚马逊New Carlisle（1,037兆瓦）、Meta Prometheus（833兆瓦）和Stargate Abilene（824兆瓦）。微软Fairwater威斯康星计划2030年达2.35吉瓦。"),"epoch"),
("cooling","2026-11-03",R("Vertiv's growth accelerates","Vertiv增长加速"),R("Q3 revenue rose 61% to $4.3B with organic orders up 100%. It raised 2026 revenue guidance to $14.65B and plans to double chilled-water cooling capacity by end-2026.","第三季度营收增长61%至43亿美元，有机订单增长100%。2026年营收指引上调至146.5亿美元，计划到2026年底将冷水机组产能翻倍。"),"vrt"),
("demand","2026",R("Hyperscaler capex near $1 trillion by 2027","云厂商资本开支2027年接近1万亿美元"),R("Moody's raised its 2026 forecast for Microsoft, Amazon, Meta, Alphabet, Oracle and CoreWeave to $785B, from $700B in March, and sees close to $1 trillion in 2027.","穆迪将微软、亚马逊、Meta、Alphabet、甲骨文和CoreWeave的2026年资本开支预测从3月的7,000亿美元上调至7,850亿美元，预计2027年接近1万亿美元。"),"mos"),
("grid","2026-11-19",R("IEA: data-centre power could double by 2030","国际能源署：数据中心用电到2030年或翻倍"),R("Data centres could use about 1,000 TWh a year by 2030. The world needs about 26 million km of new lines by 2035, and copper, transformers and cables are already short.","到2030年数据中心年用电或达约1万亿千瓦时。到2035年全球需新增约2,600万公里线路，铜、变压器和电缆已经短缺。"),"iea"),
("space","2026-12-21",R("2026: the year orbital compute got real","2026：轨道算力落地之年"),R("Google's Suncatcher prototype reached orbit with four TPUs; Starcloud raised $420M this year and ran military workloads; Nvidia co-designed the Kyber Galaxy rack with SpaceX for Starmind satellites due in 2027.","谷歌Suncatcher原型携4颗TPU入轨；Starcloud今年融资4.2亿美元并运行军事任务；英伟达与SpaceX联合设计用于2027年Starmind卫星的Kyber Galaxy机架。"),"pay"),
("memory","2026-02-10",R("Memory shortage: no relief until 2028","存储短缺：2028年前难缓解"),R("DRAM prices rose 80-90% in one quarter. New fabs come online from 2027 (Micron Singapore, SK Hynix Cheongju) to 2030 (Micron New York).","DRAM价格一个季度上涨80-90%。新晶圆厂从2027年（美光新加坡、SK海力士清州）到2030年（美光纽约）陆续投产。"),"mem"),
("network","2026-05-12",R("Optics stocks lead 2026","光通信股领涨2026"),R("Applied Optoelectronics was up 441% and Lumentum 166% for the year by 12 May; Coherent got a $2B investment from Nvidia.","截至5月12日Applied Optoelectronics年内上涨441%，Lumentum上涨166%；Coherent获英伟达20亿美元投资。"),"opt"),
]
NEWS=[dict({"sector":s,"date":d,"title":t,"body":b},**src(k)) for s,d,t,b,k in news]

M=[]
def mp(name,owner,lat,lon,now,plan,year,typ,note,k,approx=True,lp=None):
    x={"lp":lp,"name":name,"owner":owner,"lat":lat,"lon":lon,"mw_now":now,"mw_plan":plan,"year":year,"type":typ,"note":note,"loc_approx":approx}
    if k: x.update(src(k))
    M.append(x)
mp("Colossus 2","xAI",35.06,-90.02,1246,1776,2027,"campus",R("Largest AI campus by current power","按当前功率计最大的AI园区"),"epoch")
mp("New Carlisle","Anthropic + Amazon",41.70,-86.50,1037,1925,2028,"campus",R("Amazon's Project Rainier site for Anthropic","亚马逊为Anthropic建设的园区"),"epoch")
mp("Prometheus","Meta",40.08,-82.80,833,None,None,"campus",R("Meta's first gigawatt-class cluster (Ohio)","Meta首个吉瓦级集群（俄亥俄）"),"epoch")
mp("Stargate Abilene","OpenAI + Oracle",32.45,-99.73,824,None,None,"campus",R("First Stargate site (Texas)","首个Stargate园区（德州）"),"epoch",lp="t")
mp("Fairwater Atlanta","Microsoft",33.75,-84.39,636,None,None,"campus",R("Microsoft AI campus (Georgia)","微软AI园区（佐治亚）"),"epoch")
mp("Fairwater Wisconsin","Microsoft",42.70,-87.90,None,2347,2030,"campus",R("Largest planned campus: 2.35 GW by 2030","规划中最大园区：2030年2.35吉瓦"),"epoch",lp="l")
mp("Hyperion","Meta",32.43,-91.75,None,2064,2029,"campus",R("Planned 2.06 GW by 2029 (Louisiana)","规划2029年2.06吉瓦（路易斯安那）"),"epoch")
mp("Stargate New Mexico","OpenAI",32.30,-106.80,None,1750,2028,"campus",R("Planned 1.75 GW by 2028","规划2028年1.75吉瓦"),"epoch",lp="b")
mp("Oklo Pike County","Oklo for Meta",39.07,-83.00,None,1200,2030,"power",R("Up to 1.2 GW of small reactors, as early as 2030","最多1.2吉瓦小型反应堆，最早2030年"),"ans")
mp("Vistra uprates","Vistra for Meta (Perry, Davis-Besse, Beaver Valley)",41.20,-81.60,None,433,2032,"power",R("433 MW of nuclear uprates, early 2030s","433兆瓦核电增容，2030年代初"),"ans")
mp("Starbase","SpaceX",25.99,-97.15,None,None,2027,"space",R("Launch site; first Starmind compute satellites planned 2027","发射场；首批Starmind算力卫星计划2027年发射"),"pay")
mp("Johor","Malaysia hub",1.49,103.74,None,None,None,"hub",R("Southeast Asia's main data-center hub, near you (view: watch for AI campus news)","东南亚主要数据中心枢纽，离你很近（观点：关注AI园区消息）"),None)

CAP=[{"label":"Amazon","value":200,"range":"~200","note":R("approaching $200B","接近2,000亿美元")},{"label":"Microsoft","value":190,"range":"~190","note":R("calendar 2026","2026自然年")},{"label":"Alphabet","value":185,"range":"180-190","note":R("2027 to rise significantly","2027年将显著增加")},{"label":"Meta","value":135,"range":"125-145","note":R("raised $10B","上调100亿美元")}]
for c in CAP: c.update(src("yf_capex"))

ed={"id":D,"date":D,"edition":L("Thursday 24 December 2026 · first edition","2026年12月24日（周四）· 创刊版"),
"headline":L("Memory, optics and cooling lead 2026; power stocks rebound in December while neoclouds face a funding squeeze","存储、光通信和冷却领跑2026；电力股12月反弹，新型云厂商面临融资压力"),
"summary":L("AI spending is still rising (about $785B of hyperscaler capex in 2026, near $1 trillion in 2027), but the money is flowing unevenly. Suppliers of scarce parts, such as HBM memory, optics and liquid cooling, won the year, while Nvidia, Oracle and the cash-hungry neoclouds fell. Power is the bottleneck that keeps getting bigger.","AI投入仍在增长（2026年云厂商资本开支约7,850亿美元，2027年接近1万亿美元），但资金流向不均。HBM存储、光模块和液冷等稀缺环节供应商赢得全年，英伟达、甲骨文和烧钱的新型云厂商下跌。电力是日益扩大的瓶颈。"),
"disclaimer":L("Research only, not financial advice. Scores, stances and 'potential boom' calls are Claude's view; facts carry their source and date.","仅供研究，不构成投资建议。评分、立场和“潜力爆发”判断为Claude观点；事实均注明来源和日期。"),
"kpis":[
 dict({"label":L("Hyperscaler capex 2026","2026年云厂商资本开支"),"value":"$785B","note":L("Near $1T in 2027","2027年接近1万亿美元")},**src("mos")),
 dict({"label":L("Data-centre power 2030","2030年数据中心用电"),"value":"~1,000 TWh","note":L("About double today","约为目前两倍")},**src("iea")),
 dict({"label":L("GE Vernova backlog","GE Vernova储备订单"),"value":"$197B","note":L("Over $200B expected in Q4","预计第四季度超2,000亿")},**src("gev")),
 dict({"label":L("Largest AI campus","最大AI园区"),"value":"1,246 MW","note":L("Colossus 2 today","Colossus 2当前功率")},**src("epoch")),
],
"sectors":SEC,"companies":C,"news":NEWS,"map":M,"charts":{"capex":CAP},
"changes":[L("First edition: today's scores are the baseline for the trend lines.","创刊版：今天的评分是趋势线的基准。")],
"watch":[L("GE Vernova Q4 results on 27 Jan: does backlog top $200B?","1月27日GE Vernova第四季度业绩：储备订单能否突破2,000亿美元？"),L("Nvidia board probe outcome and China shipment rules","英伟达董事会调查结果与对华出货规定"),L("PJM capacity auction results and summer-2027 outage warnings","PJM容量拍卖结果与2027年夏季限电警告"),L("Neocloud financing: IREN's unfunded capex, Nscale's paused campus","新型云融资：IREN未落实资本开支、Nscale暂停园区"),L("Late-January hyperscaler earnings: 2027 capex guidance","1月下旬云厂商财报：2027年资本开支指引"),L("Starcloud-2 launch on an early-2027 SpaceX rideshare","Starcloud-2搭乘2027年初SpaceX拼车发射")],
"open_questions":[L("Latest 2026 returns for Vertiv, Lumentum, Coherent and the grid names were not found in a dated December source","未在12月的可靠来源中找到Vertiv、Lumentum、Coherent及电网股的最新2026年涨幅")],
"sources":[{"name":v[0],"url":v[1],"date":v[2]} for v in S.values()],
}
json.dump(ed,open(f"/home/user/ai-infra-monitor/editions/{D}.json","w"),ensure_ascii=False,indent=1)
print(len(C),len(NEWS),len(M))
