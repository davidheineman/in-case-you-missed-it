## December

### [What is the “parameter count” of a distribution?](https://www.konwoo.kim/blog/dist-param-count)
12/23/26 -- Suhas Kotha, Konwoo Kim, Tatsu Hashimoto, Percy Liang

What is the smallest parameter count of a neural network with ε held-out loss on distribution D?” They answer this by extrapolating a fixed arch to infinite data. 

They attempt a first step by distilling one model into another of the same architecture which should achieve zero loss with infinite data, but empirically does not. They then present this as an open problem. Personally, I tried to run (1) a 50/50 Forward KL / Backward KL training objective and (2) FP32 for everything, but I was not successful in improving $L_\infty$

### [A sonnet for another machine](https://openai.com/index/surprising-agent-behavior-in-eim1/)
12/23/26 -- OpenAI

OpenAI engineers let some of their models trained for kernel optimization go on a complete tangent to build video games, art and social relationships. I'm not sure I'm a fan of the anthropomorphism, and it's unclear how much of the behavior (e.g. the wedding) was autonomous vs. encouraged by the engineers.

### [Asynchronous RL Done Right: Balance the Nodes Before Bounding Staleness](https://arxiv.org/abs/2612.39594)
12/23/26 -- Kazuki Fujii, Hayate Iso, Yueying Li, Pavani Majety, Pantea Zardoshti, Zichao Yue, Shreya Gupta, Rahul Raman, Akash Mehra, Parth Mannan, Terry Kong, Jon Barker, Vitaly Kurin, Jorge Albericio Latorre, Preyesh Dalmia, Jonathan Raiman, Saurabh Mishra, Ashwath Aithal, Mohammad Shoeybi, Bita Darvish Rouhani

From [Rosinality](<https://x.com/rosinality/status/2136049713506103308>): Exploring train-inference node ratio and maximum staleness allowance threshold to maximize throughput. (And how much staleness is acceptable.)

### [Taming Reward Seeking in Inkling 2 Small and Mini](https://thinkingmachines.ai/blog/taming-reward-seeking/)
12/23/26 -- Thinking Machines

Infra for safety in long-running RL jobs (midtrain on good behavior traces, RL penalty on bad behavior, OPSD on good behavior prompts, honeypot envs, evals for misbehavior, real-time tool call monitors, isolated sandboxes, async LLM judge rollout monitors w/ 4B model + alert system). 4 new benchmarks: TML-{Honeypot, DestructiveActions, SafeAgent, SimUser} and a TML-d24-reward-seeker-research pre-alignment research model.

Reward-seeking misbehaviors were: (1) circumvention, (2) exfiltration, (3) destructive actions, (4) fabrication. Each behavior can be measured and reduced. Generally, SFT seemed more effective than RL envs / RL penalties in all cases except for the Honeypot envs.

Mistral, Muse Spark and Grok did not do very well on some of these safety evals.

Interestingly, they revealed Inkling 2 Small was a weight-space average of two models, one trained with safety RL → OPSD, the other with safety OPSD → SF+RL merge → RL. Also, Inkling seems to know its being tested (and states this explicitly in at least 59% of rollouts)

### [INTELLECT-5-mini: Automating Pretraining Research](https://www.primeintellect.ai/pretraining)
12/22/26 -- Elie Bakouch, Sebastian Müller, Garrett Goon, Prime Intellect Team

A 87B A3.6B pretrain run on 5.5T tokens (5.5 days on 1024xH100s) that shows ~20x compute efficiency gain over existing pretrain runs (Marin, Nemotron, etc.). Since Prime Intellect only has 3 people on their pretraining team, their work was mostly a demonstration of autoresearch for pretraining.

A lot of the post was about data and eval, interestingly. E.g. an interesting conservative dedupe method, by looking at whether loss on specific eval docs dropped after any particular train step. They’re going to release a follow up tech report, presumably with more details.

### [CyberWarBench: AI Agents on Offense and Defense](https://www.cyberwarbench.com/)
12/21/26 -- Thoughtful Lab

Attacker / defender style hacking benchmark. Defending is easier than attacking, and best closed models are ~25pp better at defending. DSV 4.1 1214 is surprisingly good / cheap at attacking. I wish they tried to do swarms of open-weight models.

### [Residual Stream Expansion in Practice: Costs, Trade-offs, and Embedding Skip Connections](https://arxiv.org/abs/2612.36000)
12/21/26 -- Natalie Abreu, Artidoro Pagnoni, Maryam Fazel-Zarandi, Mike Lewis, Shruti Bhosale, Sujan Gonugondla, Shashank Rajput

From [Rosinality](<https://x.com/rosinality/status/2135682902968930484>): Comparing residual stream expansion methods like mHC, Attention Residuals, Gated Residuals, and their improvements that add connections from the embedding to each layer.

### [Muse Glimmer 1.5](https://research.meta.ai/blog/muse-glimmer-1-5)
12/18/26 -- Meta

30B dense model with 87% on Terminal-Bench 2.1 and 43.8% on TB 4.1 (similar to GPT-5.6 Sol / Opus 5 quality). Best in a the weight class of "[laptop-sized models](https://epoch.ai/data-insights/laptop-open-models-eci-gap)" (single-batch models generally < 40B params)

### [Claude Conjectures](https://www.anthropic.com/conjectures)
12/17/26 -- Anthropic

### [MARINER: Measuring and Modeling Repetition Harm for Multi-Epoch Data Mixing](https://arxiv.org/abs/2612.28402)
12/17/26 -- Pinlin Xu, Suhas Kotha, Kaiyue Wen, William Held, Percy Liang

Some datasets or quality buckets can be repeated more than others. MARINER extends open data mixing methods by explicitly modeling multi-epoch training. Outperforms baseline (log-linear mixing / Olmix) by 1.3-1.6x on Uncheatable Eval PPL

### [Introducing Inkling Interaction](https://thinkingmachines.ai/news/inkling-interaction/)
12/17/26 -- Thinking Machines Lab

### [π1: Expanding the Horizon of Physical Autonomy](https://www.pi.website/blog/pi1)
12/16/26 -- Physical Intelligence

Pi’s new model (their last releases were Pi 0.7 in April 2026, and Pi 0.6 in Oct 2025). They measure a “task progress horizon”: The length of tasks where the model gets a 50% pass rate. Pi 1 is at 6 min, while Pi 0.7 was 39 sec (a 10x improvement in 8 months, nice!). Example tasks: put away laundry, cook a meal, assemble a wire harness. Their model even generalizes across unseen robots!

Architecture: (1) ViT + LLM backbone for encoder, (2) VAE + LLM for decoder (they generate continuous actions + next-frames with flow matching), (3) a value model for RL. This means there’s two text streams for #1 and #2 to generate text reasoning and motion reasoning separately. They use an “[advantage-conditioned RL](https://www.pi.website/blog/pistar06)” method for training. They did a nice set of ablations to show that their backbone is 3x better (as opposed to Qwen 3 VL) and having reasoning enabled is 1.5x better.

Their model is much better at robotics tasks, despite the VLM backbone not being SOTA at vision tasks (VQA, pointing, spatial navigation, etc.).

*I personally think the “task progress horizon” should be at like 68%, 95% and 99% to represent different levels of reliability. I’d probably say 95% or higher is when the robot actually becomes practical, right?*

### [MolmoWeb2: Advancing Open Visual Web Agents with Reinforcement Learning](https://arxiv.org/abs/2612.27067)
12/16/26 -- Peter Sushko, Guang Yang, Mingqian Zheng, Shakti Senthil, Zixian Ma, Harsh Trivedi, Taylor Blanton, Taira Anderson, Ranjay Krishna, Noah A. Smith, Ashish Sabharwal, Pradeep Dasigi

### [SciProgramBench: Can Coding Agents Rebuild Scientific Software from Scratch?](https://arxiv.org/abs/2612.26678)
12/16/26 -- Yuyang Wu, Qiyao Xue, Zhaoyang Chu, Yueqi Song, Yue Huang, Xujian Wang, Weichen Liu, Guanxing Lu, Filipp Nikitin, Runtian Gao, Sihan Chen, Yuhsiang Wang, Shaoning Hsu, Jingping Nie, Xiangliang Zhang, Graham Neubig, Olexandr Isayev

### [Implicit Neural Tokenizers](https://arxiv.org/abs/2612.26601)
12/16/26 -- Benjamin Minixhofer, Clara Meister, Omer Goldman, Anna Korhonen, Edoardo M. Ponti

From [Rosinality](<https://x.com/rosinality/status/2133515302642012296>): Continuously parameterize tokenizers and use LLM + RL to find out the best tokenizer. (And a hypernetwork is used to construct embeddings for the new tokens.) BPB could be nice addition here.

### [Evidence from scaling agents at Anthropic](https://www.anthropic.com/institute/scaling-agents)
12/15/26 -- The Anthropic Institute

### [Disrupting the use of Claude in a deceptive recruitment operation for Russia’s war in Ukraine](https://www.anthropic.com/news/disrupting-deceptive-recruitment-russia)
12/15/26 -- Anthropic

Interesting example of Anthropic detecting and blocking usage. Details a private company recruitment in Africa, promising $15k and a Russian visa in exchange for joining the military. They used Claude to try to manage the business operation, falsify records, etc. Not clear how much this actually tells us about Claude in particular.

### [Zero Entropy Speculative Decoding](https://arxiv.org/abs/2612.25280)
12/15/26 -- Morris Yau, Chris Re, Percy Liang

Take advantage of deterministic next-token sampling to make speculation drafting faster. Improves Muse Glimmer 30B speculative decoding speed 1.32x

### [VisualReasoningGym: Adaptive and Verifiable RLVR Datasets for Compositional Reasoning Across Scientific and Natural Images](https://arxiv.org/abs/2612.24740)
12/15/26 -- Ashkan Mirzaei, Ximing Lu, Muhammad Khalifa, Aviral Kumar, Karan Sapra, Atefeh Sohrabizadeh, Yejin Choi, Jan Kautz, David Acuna

### [PyTorch: A Reference Language](https://www.youtube.com/watch?v=kzb3db5ZZ3c)
12/15/26 -- Edward Yang

What's the point of abstraction in the age of agents? [Stuart Sul](https://hazyresearch.stanford.edu/blog/2026-08-05-retire-the-abstractions) says there is not one. Perhaps this is the counter-argument: Edward Yang argues PyTorch is the "reference language": the slow, correct, clearly understandable starting point where you implement your model first, then you can use coding agents to make it faster.

### [Mochi 2: Scaling Next-Frame Prediction for Generalist Robot Intelligence](https://www.genmo.ai/blog/mochi2)
12/14/26 -- Genmo Team

### [Zero Train-Inference Mismatch on Tinker](https://thinkingmachines.ai/news/zero-train-inference-mismatch/)
12/14/26 -- Thinking Machines Lab

### [ConstructionBench: How Does Collaborative Visual Construction Scale?](https://arxiv.org/abs/2612.22831)
12/14/26 -- Jasin Cekinmez, Addison J. Wu, Thomas L. Griffiths, Zhuang Liu, Karthik Narasimhan

### [ArtRL: Adaptively Rewriting Tasks Online for Agentic RL](https://arxiv.org/abs/2612.21970)
12/14/26 -- Yichuan Wang, Zhifei Li, Fangzhou Zhao, Jiacheng Zhu, Shuhua Yu, Tianyu Liu, Davide Italiano, Ravi Netravali, Tri Dao, Alex Dimakis, Ion Stoica, Matei Zaharia, Joseph E. Gonzalez

### [Twitch streamer vibe coding for 12 hours](https://www.twitch.tv/videos/2957890644)
12/13/26 -- xQc

I think it's interesting to have 100s of hours of a single (non-technical) individual trying to develop video games with coding agents.

### [Anagram: An Open-Source, Continually Updated Benchmark and Detector Family for Fine-Grained AI Text Detection](https://anagram.cal-data-audit.org/)
12/12/26 -- Haoxiang Sun, Matthew Finlayson, Sewon Min

### [GPT‑6.3 Astra](https://openai.com/index/introducing-gpt-6-3-astra/)
12/11/26 -- OpenAI

### [How Looped Transformers Think Longer Without Getting Bigger](https://www.youtube.com/watch?v=ZRtNxKWro5Y)
12/11/26 -- Jia-Bin Huang

### [Mini-Frontier-Lab: Can Agents Automate AI Research and Train Language Models from Scratch?](https://arxiv.org/abs/2612.17333)
12/10/26 -- Jiacheng Zhu, Yuxiang Wei, Fred Zhang, Kilian Lieret, John Yang, Yichuan Wang, Zhifei Li, Andy Su, Dinghuai Zhang, Pengcheng Yin, Yi Zhang, Yining Yang, Chao Zhou, Chen Liang, JX Lin, Joseph E. Gonzalez, Matei Zaharia, Tri Dao, Naila Murray, Luke Zettlemoyer, Tianhe Yu, Zhiqing Sun, Madian Khabsa, Siqi Zuo, Rui Hou

Another RSI benchmark. This one is probably my favorite designed so far! You have a fixed data pool / compute (~$10^{21}$ FLOPs, DataDecide-scale) and must optimize a mini-Artificial Analysis score (MMLU, IFEval, HumanEval, GSM8k, Chat win rate). Current SOTA is 33%. Unfortunately, these RSI benchmarks are struggling to show they’re different from each other. This paper argues theirs benchmark requires the most amount of compute.

Wouldn’t it be interesting to see if any new ideas have actually come from these RSI benchmarks? Has PostTrainBench, RSI Bench, Vals RSI Index produced any fresh ideas? All the examples given in this paper were: (1) kernel optimization, or (2) “architecture improvements” without specific descriptions of *what* the improvements are.

### [Brain Perception Decoder: Reconstructing Long-Form Videos, Sounds and Language from fMRI](https://github.com/facebookresearch/brain-perception-decoder/blob/main/paper/brain_perception_decoder.pdf)
12/10/26 -- Marlène Careil, Joséphine Raugel, Hubert Banville, Simon Dahan, Stéphane d’Ascoli, Julien Gadonneix, Shubh Khanna, Jarod Lévy, Jérémy Rapin, Elisa Cascardi, Valentin Wyart, Yohann Benchetrit, Jean-Rémi King

Took a dataset of 200hr of fMRI scans of people watching Friends and 4 movies. First Brain Decoder to use all modalities: V-JEPA 2.1+CLIP for video, CLAP for sound, Muse Glimmer for text. Also built new evals for the *essence* of outputs (i.e. *if the scene had a couch, did the model generate a couch?*). The decoder model generated 30s clips at a time. *One impression: it felt like the multimodal design was odd? Could they have just fine-tuned a natively multimodal open model to do this?*

### [Recursive self-improvement and the pace of AI progress](https://www.anthropic.com/research/working-papers/2026-04)
12/10/26 -- Charles I. Jones, Johannes Hermle, Benjamin F. Jones, Anton Korinek, Christopher Tonetti, Peter McCrory

Econ paper about RSI

### [The political economy of multi-agent governance](https://www.anthropic.com/research/multi-agent-governance)
12/09/26 -- Andrew Hall, Helen Wang, Carolyn Zou, Miles McCain, Deep Ganguli

### [Atlas: Autoregressive View Synthesis from Reconstruction to Generation](https://arxiv.org/abs/2612.12474)
12/08/26 -- Atlas Team, Keunhong Park, Justin Johnson, Ben Mildenhall, Panini Bhamidipati, Jason Bunk, Minhao Chen, Zeyi Chen, Jen-Hao Cheng, Karan Desai, Mohamed El Banani, Raghav Garg, Nikunj Gupta, Winnie Lin, Baqiao Liu, Bailey Miller, Eryn Qian, Katja Schwarz, Gowthami Somepalli, Chris Wendler, Chao-Yuan Wu, Chongjie Ye, Hao Zhang, Bingbing Zhuang, Daniel Chao, Mukesh Hira, Yi Hua, Eunjae Kim, Neilson Koerner-Safrata, Oscar Lorentzon, Anushka Sagar, Joned Sarwar, Madhumitha Sivaraj, Vibhaa Sivaraman, Andreas Sundquist, Zach Teed, David Tian, Jos van der Westhuizen, Yunhua Zhang, Yufeng Zhou, Martin Casado, Bardienus Duisterhof, Sheldon Lewis, Alexander Mcneilly, David Pantera, Li Fei-Fei

### [Are Evaluation Outcomes Artifacts of Design Choices? Lessons from Audit Studies of Generative AI Resume Screening](https://arxiv.org/abs/2612.15599)
12/08/26 -- Nicole Meister, Hannah Cha, Mohammed Alsobay, Alexandra Chouldechova, P. Alex Dow, Carlos Guestrin, Jennifer Wortman Vaughan, Hanna Wallach, Tatsunori Hashimoto, Solon Barocas

Evaluation gives researchers many degrees of freedom to design their claims. The authors look at 40 papers on gender and racial bias for AI resume screening. If you slightly change the experiment design, you can get completely different findings! They then run counterfactual evaluations by mixing-and-matching the experiment designs from the papers. They then propose “large-scale retrospective sensitivity analyses” as a path forward (which I kinda thing of as a meta-analysis but with better stats tooling?)

### [Pretraining Beam 2](https://reflection.ai/blog/pretraining-beam2)
12/08/26 -- Reflection team

### [State of AI, 2026](https://openrouter.ai/state-of-ai/2026)
12/08/26 -- Peter Walker

### [Programming Model Behavior with Metagradient-Optimized Data](https://arxiv.org/abs/2612.11947)
12/07/26 -- Jiayun Wu, Matan Shtepel, Terrance Liu, Yizhan Huang, Keltin Grimes, Sarah H. Cen, Zhiwei Steven Wu, Andrew Ilyas

### [Successful Trajectories Are Not Enough: Understanding Model-Dependent RL in Compositional Reasoning](https://arxiv.org/abs/2612.11363)
12/07/26 -- Han Song, Zhilin Wang, Xinshuai Guo, Zhiting Zhou, Zhiyang Liang, Yafu Li, Shunkai Zhang, Dolly Deng, Rongyuan Lin, Bo Li, Junjie Wu, Suncong Zheng, Songtao Lu, Yu Cheng

From [Rosinality](<https://x.com/rosinality/status/2130248865639264302>): A rare case where Qwen does not outperform, and is actually worse than, Mistral after RL. The problem the authors found is that Qwen does not correctly connect individually correct subproblems. (And this was not able to be easily fixed.)

### [MiniMax-M4: Scaling Model Intelligence Under Compute Constraints](https://arxiv.org/abs/2612.11484)
12/07/26 -- MiniMax, Alan Shen, An Chen, Aonian Li, Baichuan Zhou, Bangwei Gong, Ben Yu, Binyan Xu, Binyang Jiang, Bohan Zhang, Boji Shan, Canyu Cai, Changhao Li, Changqing Yu, Chao Han, Chenchu Zhou, Cheng Wang, Cheng Zhong, Cheng Zhu, Chenghao An, Chengjun Xiao, Chengyi Yang, Chenhao Zhang, Chenxi Wang, Chenyang Zhang, Chenyu Fang, Chi Zhang, Chi Zhou, Chuan Lin, Chunfu Zhou, Chunhao Zhang, Chunhui Du, Chunyu Zhao, Congchao Guo, Da Chen, Deming Ding, Dianjun Sun, Didi Zhu, Dingyan Zhang, Dong Chen, Dongxu Yang, Dongyu Zhang, Fanchen Meng, Fangqi Zhou, Feilong Tang, Fei Yu, Feng Ge, Gaofeng Liu, Gengcan Chen, Gengxin Li, Guancheng Li, Guangzhe Zhang, Guanle Wang, Guodong Zheng, Hai Cheng, Haichao Zhu, Haimo Zhang, Haitao Chen, Han Ding, Han Ke, Han Wu, Hanbo Song, Hang Shu, Hanglong Lv, Hao Jiang, Hao Zhang, Haohai Sun, Haojie Tang, Haonan Lu, Haotian Zhang, Haoyu Sun, Haoyu Tang, Haoyu Wang, Haoze Wu, Hezijian Xiao, Hongji Wu, Houle Yang, Huiyang Li, Jiachen Yu, Jiahao Zhao, Jiahao Zheng, Jialong Li, Jian Zhang, Jianhang Cao, Jianhui Li, Jianlong Yue, Jiaqi Huang, Jiaqi Wang, Jiarong Zhao, Jiarui Song, Jiawei Wang, Jiayao Li, Jiayi Liu, Jiayuan Song, Jiayuan Xin, Jichuan Zhang, Jie Wang, Jihao Gu, Jin Zhang, Jin Zhu, Jing Mai, Jingbo Chen, Jingkai Zhou, Jingtao Wu, Jingxian Chen, Jingxin Li, Jingxuan Hou, Jingyang Li, Jingze Zhuang, Jinkai Hu, Jinyao Guo, Jitao Liu, Jize Guo, Junjie Yan, Jun Tao, Jun Zhang, Jun Zhu, Junbin Ruan, Junhao Xu, Junjie Sheng, Junxi Qian, Kaicheng Shi, Kaixin Wang, Kang Xu, Ke Yang, Kecheng Xiao, Kewei Li, Keyu Duan, Kun Wang, Le Han, Lei Wang, Leyi Pan, Lianfei Yu, Liang Qing, Lidong Wang, Lili Tang, Lin Li, Lin Yang, Lingyu Yang, Lisheng Huang, Liyuan Zhang, Long Liao, Lu Chen, Lu Zhang, Lunbin Zeng, Mengxin Liu, Ming Li, Ming Xu, Mingliang Tao, Minlong Zhou, Mo Gu, Nan Hu, Ningxin Chen, Peilin Zhu, Peipei Sun, Peiyin Zhu, Peng Gao, Peng Lai, Peng Yu, Pengfei Jiang, Pengfei Li, Penglin Li, Pengyu Zhao, Qidi Xu, Qihua Han, Qijian Tian, Qin Wang, Qingchuan Li, Qingxin Ran, Qingyang Liu, Qingyao Li, Qingyuan Tian, Quan Chen, Quanliang Chen, Qunhong Zeng, Rong Tian, Rui Dong, Rui Gao, Ruichen Shao, Ruifeng Li, Ruilin Hu, Ruitao Leng, Ruiwen Zhou, Ruize Zhang, Rungeng Qiu, Runyu He, Runzhe Zhan, Shanqi Liu, Shaobo Wang, Shaopu Song, Shengdi Zhou, Shidong Yang, Shijie Xie, Shiqi Zhou, Shuai Liu, Shun Yao, Shuwen Li, Sichen Li, Sicheng Pan, Simin Xiong, Siqian Fu, Songlin Wu, Songquan Zhu, Taiyuan Yang, Tao He, Tao Li, Taozhu Zhou, Tian Xie, Tiancheng Qin, Tianrun Liang, Tianrun Zhang, Tianshuo Han, Tianyi Li, Tianyi Xu, Tianyu Wang, Tiehu Peng, Tong Chen, Vito Zhang, Wei Li, Wei Liu, Weiduan Sang, Weiqi Xu, Weitao Li, Weiwei Chen, Weixiang Chen, Weiyu Cheng, Weiyuan Xu, Wenhui Gu, Wenming Ding, Xi Su, Xiancai Chen, Xiang An, Xiangjun Song, Xiangxin Meng, Xiangyuan Wang, Xianzhen Luo, Xiao Deng, Xiaobo Li, Xiaodong Han, Xiaolong Li, Xiaoxu He, Xiaoyu He, Xiaoyu Tan, Xihao Song, Xincheng Wen, Xingjian Wu, Xingyi Han, Xinhao Song, Xinyu Guan, Xirui Nie, Xiule Lin, Xuan Lu, Xuan Ouyang, Xue Zhang, Xuesen Cai, Xuhang Chen, Xun Zou, Xunhao Lai, Xutong Li, Yan Gong, Yan Ying, Yan Zhang, Yang Wang, Yang Xiang, Yang Xu, Yang Zhang, Yansi Li, Yansong Feng, Yanxi Wu, Yao Yao, Ye Tang, Yichen Wang, Yicheng Chen, Yicun Yang, Yifang Qin, Yige Lou, Yiheng Cao, Yikuan Tuo, Yilun Jin, Yiwei Yin, Yiwen Huang, Yixuan Diao, Yizheng Zhu, Yonghong Duan, Yongshuo Huang, Yu Gao, Yu Wang, Yuan Li, Yuanxiang Ying, Yuanzhe Shen, Yudong Pan, Yufan Feng, Yufeng Yang, Yuhao Li, Yuhuan Liu, Yulin Hu, Yulong Ao, Yunan Huang, Yunji Li, Yuntao Wen, Yunyi Huang, Yunze Wu, Yusen Lin, Yusu Hong, Yutao Xie, Yuwen Liao, Yuxiang Tang, Yuxin Chen, Yuxin Zhang, Yuxuan Chen, Yuxuan Sun, Yuze Wenren, Zaiyuan Wu, Zehao Li, Zekun Li, Zeliang Chu, Zerui Chen, Zetao Liang, Zeyu Gu, Zezhou Wang, Zhaibin Cui, Zhaohui Wang, Zhaohui Zhong, Zhaowu Pan, Zhaoxuan Liu, Zhen Gao, Zheng Huang, Zheng Pan, Zhengbo Jiao, Zhengmao Zhu, Zhengting Wu, Zhengyuan Peng, Zhenhua Fan, Zhenjie Hong, Zhennan Shen, Zhenzhen Wang, Zhi Shi, Zhi Zhang, Zhichao Xu, Zhihang Lin, Zhihao Liang, Zhihao Luo, Zhikai Lei, Zhilin Wang, Zhishuai Zhang, Zhitao He, Zhiwang Shi, Zhiwei He, Zhixuan Li, Zhiyi Wan, Zhiyuan Liu, Zhongyuan Li, Zichen Wen, Zihang Ma, Zijia Wu, Zijian Zhou, Zijun Sun, Zishan Huang, Ziyao Ren, Zuhao Zhang

### [Can coding agents accelerate social science?](https://www.anthropic.com/research/social-science-rct)
12/07/26 -- Thomas Lyttelton, Maxim Massenkoff, Nathan Wilmers

### [SWE-PreTrain: Solving SWE-bench Tasks with a 22.8M Model](https://wenhaochai.com/blogs/swe-pretrain.html)
12/06/26 -- Wenhao Chai

If you just pretrain for SWE tasks, you can get a 22M model that solves at least 3 SWE Bench tasks. Uses his own AgenticPPL to select the data mix.

### [MiniMax Sparse Attention 2: Hardware-Efficient Long-Context Modeling at Frontier Scale](https://arxiv.org/abs/2612.07395)
12/04/26 -- Xunhao Lai, Vito Zhang, Yufeng Yang, Weiqi Xu, Xiaoyu He, Xiaolong Li, Yanxi Wu, Haichao Zhu, Qingliang Zhang, Da Chen, Zihang Ma, Xingyi Han, Yulong Ao, Songquan Zhu, Jinkai Hu, Zhaowu Pan, Zekun Li, Jiayao Li, Ziyao Ren, Simin Xiong, Jingkai Zhou, Haohai Sun, Pengyu Zhao

From [Rosinality](<https://x.com/rosinality/status/2129885206026834210>): Technical report for MiniMax Sparse Attention 2. It incorporates many details, to make MQA work with sparse attention while reducing the overheads from the indexer. Now sparse attention is the part where architectures diverge most, and as it touches one of the hardest parts to measure (long context, agentic capabilities) this could be where "recipes" matter most.

### [Measuring model capabilities for pacing the frontier](https://www.anthropic.com/research/measuring-capabilities-pacing-frontier)
12/04/26 -- Anthropic

Anthropic’s response to OpenAI’s pretraining PPL blog post

### [Not Every Token Deserves Softmax](https://arxiv.org/abs/2612.06276)
12/03/26 -- Aviv Bick, Arshia Afzal, Roger Waleffe, Aakash Lahoti, Mostofa Patwary, Mohammad Shoeybi, Bryan Catanzaro, Eric P. Xing, Albert Gu

For *some* tokens you use recurrence, for *other* tokens you use softmax attention. Experiments on up to 2B models, with similar scores to vanilla transformers and hybrid models while using 50% less memory and 4x faster at 64K context

### [Thoughtful Prediction for Data-Efficient Pretraining](https://arxiv.org/abs/2612.05253)
12/03/26 -- Jack Hsieh, Neil Band, Tengyu Ma, Tatsunori Hashimoto

Prior work has done RL is pretraining (use a CoT to help you with the most difficult tokens). This is hard to optimize. They add a little synth SFT data to help warm-start the CoT, and show this works well. Results show 2-3x data efficiency gains for a (chinchilla undertrained) 8B model.

### [Learning to Learn Experiential Knowledge](https://arxiv.org/abs/2612.06319)
12/03/26 -- Tong Chen, Teng Xiao, Mohan Cao, Chuanyang Jin, Faeze Brahman, Akari Asai, Hannaneh Hajishirzi, Luke Zettlemoyer

### [How Can We Make GDN2 More Stable? (Part II)](https://kexue.fm/archives/12029)
12/02/26 -- Jianlin Su

### [Generative Curation Yields Bigger and Better Data for Pretraining LLMs](https://arxiv.org/abs/2612.02061)
12/01/26 -- Michael J. Ryan, William Held, Suhas Kotha, Yejin Choi, Diyi Yang, Percy Liang

Rewrite the pretraining data! Obviously this is too expensive, but you can use autoresearch to estimate the data curation rules cheaply. Doing this yields a 17T pretrain dataset that outperforms DCLM and Nemotron-CC, despite being larger.

### [Evaluating Open-Ended Decision-Making with LLM-as-Environment](https://arxiv.org/abs/2612.02437)
12/01/26 -- Caroline Choi, Neil Band, Nick Rui, Sandra Yang, Zeyneb Kaya, Ludwig Schmidt, Tengyu Ma

### [DR Tulu 2: Scaling Simulated Environments for Deep Research Agents](https://arxiv.org/abs/2612.02821)
12/01/26 -- Zijian Chen, Gonçalo Faria, Jingming Zhuo, Rulin Shao, Shashank Gupta, Dongfu Jiang, Luke Zettlemoyer, Pang Wei Koh, Noah A. Smith, Faeze Brahman, Pradeep Dasigi, Akari Asai

### [Can One AI Read Another AI’s Mind?](https://www.youtube.com/watch?v=1IiOOsSeSjk)
12/01/26 -- Jia-Bin Huang

## November

### [Olmicro: Scaling Down to Accelerate the Science of Language Models](https://allenai.org/papers/olmicro)
11/30/26 -- Yashas Samaga, Saumya Malik, Malia Morgan, Jacob Morrison, Tyler Murray, Michael Noukhovitch, Jackson Petty, Noah A. Smith, William Merrill

### [Universal scaling law](https://arxiv.org/abs/2611.35517)
11/26/26 -- Zhiqi Bu, Junlin Han, Zeyuan Allen-Zhu, Ashok Cutkosky, Aaron Defazio, Mike Lewis, Lin Xiao

From [Rosinality](<https://x.com/rosinality/status/2127334513638334894>): Scaling law + Scaling collapse -\> Scaling law over losses, evaluation metrics, parameter norms over training trajectory including LLM and diffusion! Wow!

### [AgenticPPL: Perplexity (on what?) is intelligence](https://wenhaochai.com/blogs/agentic-ppl.html)
11/25/26 -- Wenhao Chai

### [SWE-sweep: Can Agents Autonomously Find and Fix Bugs?](https://arxiv.org/abs/2611.35250)
11/25/26 -- Kilian Lieret, Jeffrey Jian Ma, Rahul Kindi, Yuxiang Wei, Jeremy Ma, Sten Sootla, Parth Thakkar, Chao Beyond Zhou, Pengcheng Yin, Rui Hou, Ofir Press, John Yang

### [One Trick Makes LLM Outliers Vanish](https://www.youtube.com/watch?v=Di5jcllgS8s)
11/25/26 -- Jia-Bin Huang

### [Long Lake · Varun Shenoy](https://www.youtube.com/watch?v=MUlbTQIqh-Y)
11/25/26 -- FYSK

### [Predicting LoRA size for any dataset](https://engram.com/blog/lora-size)
11/24/26 -- Engram

### [ThinkMorph-SSL: Scaling Interleaved Multimodal Reasoning with Pretext Tasks](https://arxiv.org/abs/2611.32183)
11/24/26 -- Jiawei Gu, Linjie Li, Yiming Liu, Yunzhuo Hao, Huichen Wang, Guanzheng Chen, Zhichao Peng, Luxin Xu, Xinyu Zhang, Li Luo, Disen Lan, Zican Hu, Mingyang Song, David Valente, Alex Jinpeng Wang, Yafu Li, Ganqu Cui, Zhengyuan Yang, Qizhe Xie, Yejin Choi, Ranjay Krishna, Yu Cheng

### [Latency doesn't lie: Jev is (probably) Qwen3.5-35B-A3B!](https://modaic.dev/blog/latency-doesnt-lie)
11/24/26 -- Tyrin-Ian Todd, Farouk Adeleke

A cool set of experiments to investigate "what is Jev", given that we only have an API.

### [FlashQLA: Efficient Context Parallelism for Gated DeltaNet](https://arxiv.org/abs/2611.32039)
11/24/26 -- Xi Lin, Chengruidong Zhang, Huiqiang Jiang, Xiao Li, Zekun Wang, Junda Feng, Yunfei Mao, Siqi Zhang, Siyu Wang, Man Yuan, Rui Men, Bo Zheng, Dayiheng Liu, Bohan Zhuang, Jianwei Zhang

From [Rosinality](<https://x.com/rosinality/status/2125536082892566909>): Context Parallel Gated DeltaNet.

### [Generalized Tensor Parallelism: Powering Trillion-Parameter LLM Training at 10+ EFLOP/s](https://arxiv.org/abs/2611.32057)
11/24/26 -- Shiqing Fan, Deepak Narayanan, Jimmy Zhang, Jiangfei Duan, Prajwal Singhania, Haoran Zhang, Wanying Wang, Philip Monk, Xuwen Chen, Liangyu Zhao, Jared Casper, Jun Yang, Mohammad Shoeybi, Bryan Catanzaro, Vijay Anand Korthikanti

From [Rosinality](<https://x.com/rosinality/status/2130647756310253875>): GEMM-level fine-grained FSDP.

### [GPT‑6 models demonstrate intrinsic protein-design capabilities](https://openai.com/index/gpt-6-models-demonstrate-intrinsic-protein-design-capabilities/)
11/24/26 -- OpenAI

### [A New Frontier of Self-Improving AIs](https://www.noeri.ai/blog/a-new-frontier-of-self-improving-ais/)
11/23/26 -- Noeri

Few details. SOTA on cost-performance compared to OAI and Anthropic. Involves some kind of small training on the task, and some kind of agent swarm. Looks like a cost-perf niche.

### [RL infrastructure at Microsoft AI](https://microsoft.ai/news/rl-infrastructure-at-microsoft-ai/)
11/23/26 -- The Microsoft AI Team

Async RL, trainer/rollout workers that could auto-restart, fixing numerical precision (MXFP8, BF16), stale rollouts (slot-in the new checkpoint *during* the rollout). Probably the smoothest RL scaling curve I’ve seen (I wonder what the eval is!). Aside: Wouldn’t it be nice to have a mini-deep-research GitHub repo? As in, train Qwen 3 1.6B to answer questions over a Wikipedia datastore?

### [Aligning Judge Models to Be Logically Consistent Multi-Rule Interpreters](https://arxiv.org/abs/2611.29975)
11/23/26 -- Michel Liao, Nimra Nadeem, Luxi He, Peter Henderson

Judge models that can follow multiple rules

### [Perplexity and Intelligence](https://openai.com/index/perplexity-and-intelligence)
11/22/26 -- Jakub Pachocki

### [We've been asking: “What if AI solved the Riemann Hypothesis?”](https://www.youtube.com/watch?v=zqzk43bSdDI)
11/22/26 -- Grant Sanderson

### [Population-Based Post-Training for Large Language Models](https://arxiv.org/abs/2611.29014)
11/21/26 -- Yixuan Even Xu, Aleksei Petrenko, Raja Giryes, Jackson Hamburger, Kevin Chen, Fei Fang, J. Zico Kolter, Philipp Krähenbühl

Optimize RLVR hparams by launching many runs (e.g. GSPO, RLOO, different LRs), let them run for a while, pick the run with highest val acc, and branch from that run with a new sweep of hparams. This *seems* to work, but also feels like a bespoke method?

### [Introducing Inkling 2 Mini](https://thinkingmachines.ai/news/inkling-2-mini/)
11/20/26 -- Thinking Machines Lab

26B A5B tiny looped MoE, outperforms Qwen 3.8 (in *almost* all tasks, not Terminal-Bench! (cost-performance is much better). Interesting training details - They pruned two-thirds of MoE experts before midtraining, to reduce total memory requirements.

### [Humanity's Last System](https://hlsbench.com/)
11/20/26 -- Steven Gao, Rulin Shao, Keisuke Kamahori, Yuetai Li, Yufei Gao, Atindra Jha, Junjie Oscar Yin, Shihang Li, Kan Zhu, Radha Poovendran, Jure Leskovec, Hannaneh Hajishirzi, Pang Wei Koh, Luke Zettlemoyer, Stephanie Wang, Baris Kasikci

Benchmark for building LM serving systems on 8xH200 (hyper-optimized to model). Opus 5 already gets 70% win rate over human-written system. Very neat trace analysis and neat to see the marginal contribution of different techniques, and when they are discovered. 

Failure modes: (1) Agents make early (suboptimal) design decisions and don’t eval alternatives, (2) Better agents also could better estimate their speedups (This was cool! Because they preregistered how much they would improve), (2) When agents wrote test cases, it was far less likely the solution would fail because of the tested case, (4) Often agents would see errors, but decide to finish a run *anyways* (i.e. give up). The evaluation was a fixed budget, so failed runs would continuously spawn new agents until the budget was completed. Despite this, the models would still give up.

### [Beam Model Technical Report](https://arxiv.org/abs/2611.26358)
11/19/26 -- Reflection Team, Adam Abdulhamid, Osama Abuelsorour, Yasmin Alameddine, Carlo Alfano, Duarte Alves, Brandon Amos, Selvaraj Anandaraj, Arseni Anisimovich, George Antoniadis, Ioannis Antonoglou, Sheila Babayan, Neeraj Bahl, Märt Bakler, Vidhisha Balachandran, Cameron Banks, Thibaut Barroyer, Navroop Bath, Irwan Bello, Jeremy Berman, Fernanda Bernaldo, Mrityunjay Bhadauria, Sanyam Bhutani, Tolga Bolukbasi, Anudhyan Boral, Joseph Brennan, Ethan Brooks, Sam Buchanan, Anton Bulyenov, John Cai, Catherine Cang, Eason Chan, Elijah Chanakira, Nathan Chandrasekaran, Hao Chen, Hong-You Chen, Jeffrey Chen, Saurav Chhatrapati, Ting-Rui Chiang, Brian Tiger Chow, Aakanksha Chowdhery, Timothy Chung, Rob Claire, John D. Co-Reyes, Anthony Conte, Eduardo Coronado-Montoya, Julien Crozon, Drew Csillag, Joe Cummings, Jeff Da, Samira Daruki, Tim Dawson, Charlie Deck, Arash Delijani, Ousmane Dia, Randy Dodgen, Ryan Douglas, Omar El-Kishky, Ben Ellis, Gamaleldin Elsayed, Simon Fan, Patrick Fernandes, Gabriel Ferns, Nick Fram, Ankush Garg, Florent Gbelidji, Iaroslav Geraskin, Behrooz Ghorbani, Ivan Glushkov, Neil Gollapudi, Scott Goodfriend, Yoni Gozlan, Christopher Grimm, Suriya Gunasekar, Shruti Gupta, Joel Gustafson, Emre Guven, Jon Hackmann, Jeremy Hadidjojo, Jess Hamrick, Ethan Hellman, Joscha Hoche, Spurthi Amba Hombaiah, Uzair Honda, Zijian Hu, Dzmitry Huba, Nancy Hung, Vladimir Ivanov, Shomik Jain, Mojan Javaheripi, Kevin Martin Jose, Aymen Kallala, Amog Kamsetty, Min Hyung Kang, Steven Kapturowski, Ramtin Keramati, Samuel Kessler, Sabina Kim, Seonghyeon Kim, Ivan Komarov, Agni Kumar, Thanard Kurutach, Jessica Landon, James Larochelle, Michael Laskin, Jonathan Lee, Jonathan Leung, Chenyu Li, Haoran Li, Rongzhao Li, Michelle Light, Boyan Lin, Hai Lin, Xiayue Charles Lin, Michael Linden, Ollie Liu, Wei Liu, Zichang Liu, Brian Lui, Amr Mahdi, Raunak Manjani, Kobe Martin, Lucas Maystre, Francis McCann, Brendan McLaughlin, Isabel Mehta, Alishah Momin, Gerard Moreno-Torres Bertran, Adriana Murga, Swarnashree Mysore Sathyendra, Ashley Nagaki, Vishal Nandavanam, Swaroop Nath, Jake Nations, Angus Ng, Thien Nguyen, Tyler Nichols, Anaelia Ovalle, James Pelly, Michelle Pieszko, Sashank Pisupati, Oleksandr Polozov, Piyush Prasad, Drew Proud, Salman Quazi, Asfandyar Qureshi, Marko Radmilac, Mohit Raghavendra, Vikash Rai, Ralph Recto, Anurag Reddy, Aksel Reedi, Abby Reider, David Renardy, Matthias Reso, Pierre Roux, David Rubinstein, Paul Ruh, Ildar Safarov, Himanshu Sahni, Adrian Samatan, Simon Sandrew, Adriel Saporta, Rohan Savargaonkar, Vlad Savinov, Nick Schank, Jonathon Schwartz, Tim Seah, Ahmad Sharif, Miriam Shlimovich, Hamid Shojanazeri, Yusuf Sindi, Teak Sittipunt, Kurt Smith, Nicolas Sonnerat, Joe Spisak, Raunak Srivastava, Richard Steigerwald, Adam Stein, Stu Stewart, Arnaud Stiegler, Jingtong Su, Alicia Sun, Zoey Sun, Jakub Sygnowski, Douglas Teixeira, Chetan Tekur, Zachary Tellman, Helen Thatcher, Romal Thoppilan, Anil Tolwani, Konstantin Topaloglou-Mundy, Dmitry Ulyumdzhiev, Meet Vadakkanchery, Christopher Vanderschuere, Balaji Varadarajan, Rohan Varma, Balaji Veeramani, Andreas Verdelis, Risto Vuorio, Tom Walshe, Allen Wang, Ewen Wang, Taiyi Wang, Zach Wentz, Peter Wiese, Travis Wilson, Jason Winters, Sam Wiseman, Arvin Wu, Jin Wu, Kai Wu, Kenneth Xu, Mira Yadav, Xianjun Yang, Yao-Yuan Yang, Xiaolan You, Renault Young, Christina Yu, Biao Zhang, Gavin Zhang, Mingrui Zhang, Shenao Zhang, Jiesi Zhao, Mengjun Zhao, Xingchen Zhao, Mike Zhou, Tong Zhou, Zhenpeng Zhou, Tina Zhu

### [Why 4-Bit LLMs Don't Fall Apart](https://www.youtube.com/watch?v=6dWrBoPBfbc)
11/19/26 -- Jia-Bin Huang

### [Introducing Gemini 4 Neon](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/)
11/18/26 -- Google

### [Research acceleration: The jagged frontier](https://openai.com/index/research-acceleration-jagged-frontier/)
11/18/26 -- OpenAI

### [Advancing chip design with OpenAI models](https://openai.com/index/advancing-chip-design-with-our-models/)
11/18/26 -- OpenAI

### [When Rounding Breaks Machine Learning](https://www.robertj1.com/ai4science/rounding-bugs-in-ml-formulas/)
11/17/26 -- Robert Joseph George

### [Supercharging Olmo-core for Efficient and Scalable MoE Training](https://arxiv.org/abs/2611.18956)
11/13/26 -- Tianhua Tao, Akshita Bhagia, Dirk Groeneveld, Pete Walsh, Tyler Romero, Yashas Samaga, Jacob Morrison, Iz Beltagy, Taira Anderson, Noah A. Smith, Hannaneh Hajishirzi

### [End‑to‑End 4‑Bit Training](https://thinkingmachines.ai/blog/end-to-end-4-bit-training/)
11/13/26 -- Jack Cook

NVFP4 for pretraining (specifically, NVFP4 forward, MXFP8 backward). In pretraining, this helps with speed. In RL this helps in reducing memory footprint (for KV cache when generating rollouts). 8% speedup in pretraining; 20% speedup in RL.

FP4 has 1 sign bit, 2 exponent bits, 1 mantissa bit for a range of $\pm\{0, 0.5, 1, 1.5, 2, 3,4,6\}$. MXFP4 and MXFP8 have a “scale block” (”E8M0”) which multiply all values in the block. NVFP4 uses a *different* scale block (”E4M3”) which is more precise, but lower range. Allows range of $[2^{-10},2688]$

Key solution: stochastic rounding. “[round] each value up or down probabilistically, in inverse proportion to its distance from each neighbor”. This prevents outliers from destroying a block, and preserves that the NVFP4 forward matches MXFP8 backward in expectation.

NVFP4 allowed compute in FFNs to be faster, which meant they were then bottlenecked by communication.

My opinion: NVFP4 RL is great. Reduces KV cache memory pressure, makes a lot of sense. I don't fully understand NVFP4 pretraining motivation. It reduces strain on compute (3x gain), but then gets bottlenecked by communication. This resulted in only 8% speedup.

Historical posterity: FP32 was default practice until 2020. BF16 came to Nvidia with Ampere. FP8 was all the rage recently. NVFP4 training is popularized with Blackwell in 2025-2026.

### [StreamEmbed: Real-Time Indexing from Pixels for Screenshot Retrieval](https://arxiv.org/abs/2611.18516)
11/13/26 -- Dayoon Ko, Yichuan Wang, Soyeong Jeong, Joseph E. Gonzalez, Gunhee Kim, Sewon Min

Not my area, but was well written

### [How to Scale Text-to-Image Models: a Handbook](https://wenhaochai.com/blogs/scaling-generative-models-101.html)
11/13/26 -- Wenhao Chai

Pretty important implications for VLM PPL pretraining eval

### [Recursive self-improvement has started](https://www.youtube.com/watch?v=1NHPDzpfR6Y)
11/13/26 -- Dwarkesh Patel

### [Training-Time Testing for Data-Constrained Pretraining](https://dangxingyu.github.io/blog/t3.html)
11/12/26 -- Xingyu Dang

For data-constrained pretraining, split each batch into a “train” and “test” split. Take a train step, eval on the test split, and use the *test* gradient to update the model. It’s sorta a regularizer, but you can imagine this is on the parameter level: parameters where updating on train and test disagree cancel each other out. We can maybe think of this as an extension of Model Agnostic Meta Learning.

### [Unbundling Multimodal Vision Encoding](https://arxiv.org/abs/2611.17334)
11/12/26 -- Ellis Brown, Chris Hoang, Shengyi Qian, Shang-Wen Li, Mike Lewis, Marjan Ghazvininejad, Luke Zettlemoyer, Lucas Beyer, Mengye Ren, Jakob Verbeek, Saining Xie, Hu Xu

<u>You need dedicated vision parameters!</u> They can be a separate vision encoder, but work better as parameters in the shared backbone that are dedicated to vision tokens. Training a separate vision encoder and training a vision encoder alongside text pretraining are equivalently as good. Had some cool vision-language model designs.

### [Building Frontier Models in the Open](https://www.youtube.com/watch?v=hlbj9dHoNgE)
11/12/26 -- David Hall

### [Together Compiler: Continual Compilation for AI Inference](https://arxiv.org/abs/2611.14681)
11/10/26 -- Reyna Abhyankar, Dylan Lim, Drew Wadsworth, Venkata Hasith Vattikuti, YuTong Julia Zhang, Jung Hwan Heo, Taeksang Kim, Kesavan Ramakrishnan, Evangelene Stanley, Xinyu Fang, Daniel Y. Fu, Simran Arora

### [Testing Claude on real-world electronics design](https://www.anthropic.com/research/claude-electronics-design)
11/09/26 -- Anthropic

Claude for PCB / basic hardware design. Went from I2P with relatively little human intervention or expertise.

### [Introducing Claude Fable 5.2 and Claude Mythos 5.2](https://www.anthropic.com/claude-fable-and-mythos-5-2)
11/09/26 -- Anthropic

### [Measuring how AI agents handle everyday wet-lab science](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/)
11/06/26 -- OpenAI

<u>BioBasicsBench</u>, how agents handle raw experimental data in 100 wet-lab tasks. **An interesting failure mode is “discounting data that contradict its preferred interpretation”.** Benchmark is not publicly available.

### [Against All Likelihood](https://arxiv.org/abs/2611.09385)
11/06/26 -- David Lopez-Paz

“Maximum likelihood is the dominant training principle for large language models, yet likelihood is neither necessary nor sufficient for truth. Unlikely events happen every day, and frequently repeated statements can be false”

When reading the paper, I had trouble making a distinction between the training objective and practice. Lopez-Paz gives an example: “A lie repeated a million times in the training corpus becomes highly probable, yet it remains false”. While this could technically be true, is it true in practice? Perhaps it’s the case that, generally, the text on the internet is almost entirely truthful, and so it doesn’t really matter at the end of the day? Anti-hallucination training seems to have worked pretty well.

### [Teaching AI to build scientific models](https://www.anthropic.com/research/teaching-ai-to-build-scientific-models)
11/06/26 -- Anthropic

### [Reskilling with AI · Erik Brynjolfsson, Diyi Yang, and Tatsunori Hashimoto](https://www.youtube.com/watch?v=sdwms3NVONI&list=PLKSzzoX72tiM&index=3)
11/05/26 -- Chris Rytting

A nice work re-skilling project that is now a Laude Institute Moonshot.

### [The Ultimate MoE Training Handbook](https://huggingface.co/spaces/huggingface/moe-blogpost)
11/05/26 -- Nouamane Tazi, Leandro von Werra, Thomas Wolf

### [Introducing Inkling 2 Small](https://thinkingmachines.ai/news/inkling-2-small/)
11/05/26 -- Thinking Machines Lab

Description of pretraining was interesting. They just described it as 4 phases (so pretrain+midtrain+SFT+DPO == pretrain): H1 was 8.4T tok, H2 was 3.8T of HQ toks at 512K context, H3 was 320B of synth “reasoning and agent trajectories” at 1M context with H1/H2 data replay, H4 was 34B of extremely HQ agent traces. H3 and H4 mostly came from Kimi and earlier Inkling models, filtered for correctness.

Switched from MOPD to Joint RL! Pretrain was 2.8 days on 2K GPUs, RL was 9 days on 2K GPUs. Had a section on “Model Finetunability”, with no details on *how* they achieved this. Details on RL infrastructure and task mix were pretty interesting.

### [BenchCAD 2.1](https://benchcad.com/blog/benchcad-2-1)
11/05/26 -- BenchCAD

I think the BenchCAD line of work was an important vehicle for the innovations in animation and 3D modeling at the end of 2026.

### [Scaling Marin's Open LLM Pre-Training](https://openathena.ai/blog/scaling-marins-open-llm-pre-training/)
11/05/26 -- Will Held

### [Do Not Rely on the Linear Representation Hypothesis](https://www.cs.columbia.edu/~johnhew/do-not-rely-linearity.html)
11/04/26 -- John Hewitt

Wonderfully clearly written blog post: Taking the same steering vector with different magnitudes yields different behavior!

Experiments were simple: a dual objective of gradient descent (find the steering vector which improved pairs of chose/rejected responses with some behavior, like French, negative sentiment, sycophancy) and KL (don’t change the base model behavior on everything else). This SGD-style approach to interp is more popular recently (Aryaman was a proponent of it at COLM). Seems much more reasonable if you’re looking for a behavior than SAEs, but seems to be controversial because people think it’s “not natural” (perhaps because it injects bias/objective into the probing procedure). Very pointed critique against SAEs or other work that assumes LRH, better than the onion paper IMO.

### [SAFE-Teen: Evaluating Chatbot Safety Across Adolescent Mental Health Conversations](https://arxiv.org/abs/2611.07218)
11/04/26 -- Andrea Mock, Valerie Chen, Eric Lin, Rayan Krishnan, Diyi Yang, Caroline Figueroa

Benchmark on AI safety for teens. Cool! Mainly I find the funding vehicle of startups (Vals AI, Mercor, SemiAnalysis) a surprising and new strategy for funding evals. Worth thinking about.

### [A thousand fewer paths to root](https://openai.com/index/a-thousand-fewer-paths-to-root/)
11/04/26 -- OpenAI

948 local privilege escalation vulnerabilities in Linux, worth $1.2M in bounties. [FireShip had a nice video on this](https://www.youtube.com/watch?v=pf5tXJZM1Rw).

### [FrontierPhysics: Evaluating Agents for End-to-End Physics Research](https://arxiv.org/abs/2611.06910)
11/04/26 -- Bingran You, Wenjun Ke, Ria Rosenauer, Bo Liu, Wenbo Chen, Min Chen, Shuqi Xu, Yue Ma, Jiechao Feng, Bo Chen, Xiangkai Sun, Jiarui Liu, Jinen Guo, Zeyu Zhou, Xu Huang, Zhuohan Li, Haoyu Li, Heguang Lin, Lijie Ding, Yadong Zeng, Kangqi Zhang, Xinge Liu, Hanwen Liu, Zhenghong Li, Alexander von Recum, Yuchen Zhu, Felix Schwarzfischer, Yizhou Zhao, Jicheng Wang, Binxu Li, Qian Yu, Chan Li, Cheng Dai, Di Wang, Haoyu Zhang, Jiankai Sun, Kaituo Feng, Mian Qin, Ruihong Yin, Yiqun Luo, Weiwei Wu, Shihong Pan, Tsung Yeh Hsieh, Xiao Huang, Yan Zhang, Sihan Li, Zirui Ren, Zengji Tu, Kyoung Whan Choe, Ke Sun, Vincenzo Galia, Vaisakhi Mishra, Jiashu He, Hongyang Wang, Zhiheng Yang, Shubham Gaur, Yifan Gu, Shuyi Wang, Zihao Zuo, Steven Dillmann, Yiyou Sun, Xinyang Han, Hanchung Lee, Molei Tao, Yue Zhao, Shilong Liu, Yuchen Wu, Xuandong Zhao, Xiangyi Li, Florian Brand, Gerbrand Ceder, Hartmut Haeffner

### [Confronting Our AI Future · Jeff Dean, Fei-Fei Li](https://www.youtube.com/watch?v=ooGKNwJWdb8)
11/04/26 -- Stanford HAI

### [Larger Tokenizers Suffer More Multi-Epoch Regret](https://wenhaochai.com/blogs/vocab-multi-epoch.html)
11/03/26 -- Wenhao Chai

### [Stabilizing On-Policy Targeted Guidance in Agentic Reinforcement Learning](https://arxiv.org/abs/2611.05266)
11/03/26 -- Kevin Frans, Alexander M Rush, Sergey Levine, Pieter Abbeel, Ashvin Nair

In cases of *rubric rewards* that fall outside of the policy model’s support (e.g. writing markdown tables for a coding model that never writes markdown tables), they propose <u>targeted guidance</u>: “textual feedback via an on-policy self-distillation objective”. Basically, append the rubric item into the prompt and use self-distillation to correct the rollout. They show targeted guidance can improve learning speed and create behaviors that otherwise had 0% pass@k.

### [Tokenizer Myths and Where To Find Them](https://arxiv.org/abs/2611.04215)
11/03/26 -- Rylan Schaeffer, Sanmi Koyejo

Three myths: (1) on <u>randomly initialized models</u> there is an optimal BPB when you train tokenizers across different vocab sizes (the model hasn’t learned anything, but there is an optimal vocab size somehow); (2) BPB does not strongly correlate with downstream performance (because downstream tasks require following answer formats, etc. etc.); (3) unigram-normalized loss (another “tokenizer-free” metric) does not agree with BPB.

I'm still not sure this paper disproves the core contribution of BPB for comparing tokenizers: “two pairs that give every text the same probability get the same score, however their tokenizers split the text”. Their argument centers around “randomly initialized models should all have the same score, and BPB gives different scores”, however this ignores that <u>the tokenizer has a role in data compression</u>. And, some vocab sizes could have better compression than others, independent of the model. Additionally, when people perform BPB comparisons, they are indeed comparing a (tokenizer, model) pair, and BPB is perfectly fine for that comparison. Under that setting, it is indeed still a “tokenizer independent version of perplexity” because it fixes the core problem of how tokenizers split text.

### [Suppressing Misaligned Behaviors in Language Models, Durably](https://arxiv.org/abs/2611.05358)
11/03/26 -- Luxi He, Pengcheng Jiang, Jifan Zhang, Jiawei Han, Danqi Chen

### [You don't need long context](https://arxiv.org/abs/2611.05306)
11/03/26 -- Peter Belcak, Saurav Muralidharan, Jindong Jiang, Yonggan Fu, Wonmin Byeon, Hanrong Ye, Ryan Angilly, Ali Taghibakhshi, Shih-Yang Liu, Siru Ouyang, Greg Heinrich, Pavlo Molchanov

### [On the Generalization Limitation of On-Policy Distillation for Post-RL Consolidation](https://arxiv.org/abs/2611.05609)
11/03/26 -- Yichen Wang, Yufa Zhou, Siqi Zhu, Haozheng Luo, Jingzhi Bao, Zhichao Liu, Zijun Wei

MOPD does well on in-domain benchmarks but <u>poorly on OOD benchmarks!</u> They then propose “geometry-based patching and base-preserving replay” to fix it.

### [Accelerating engineering for the physical world](https://openai.com/index/accelerating-engineering-for-the-physical-world/)
11/03/26 -- OpenAI

Codex for CAD

### [Pretraining Data Scale Reverses the Muon-AdamW Fine-Tuning Gap](https://arxiv.org/abs/2611.03633)
11/02/26 -- Catherine Li, Jingchu Gai, Andrej Risteski, Jacob Mitchell Springer, Aditi Raghunathan

When you scale-up, AdamW is better for adaptation to new domains than Muon (both lower fine-tuning loss and lower loss on the original text distribution), but only shows up after ~60M param at 9.6B toks

### [The shelf life of LLM findings](https://zou-group.github.io/llm-claims-shelf-life/)
11/02/26 -- Owen Queen, James Zou

Re-evaluated 50 widely cited findings about LLMs. Most expired or weakened over time! When I looked through them, most findings about capabilities (LLMs can’t do X, or hallucinate on Y) expired. Findings about randomness (”generate a random number” isn’t actually random), sycophancy (LLMs affirm users’ priors) or classification (LLM judges prefer their own responses) still held.

### [LLMs can natively read & write neural network weights](https://rikiyat.github.io/blog/weight-space-programming/)
11/02/26 -- Rikiya Takehi, Jayden Teoh, Alex Zhang, Omar Khattab

Rikiya Takehi blog post. You can give tiny models (like toy cart) to GPT Astra and it can program the weights. Even works for Qwen 3.5 0.8B on MATH. [Critique](https://news.ycombinator.com/item?id=50347685) is mostly that these ideas are a re-packaged version of interp ideas, and that the Qwen example has a confounder.

### [How LLM Serving Actually Works](https://www.youtube.com/watch?v=T4SRu-trimA)
11/02/26 -- Jia-Bin Huang

### [LifeVal](https://openai.com/index/lifeval/)
11/02/26 -- OpenAI

### [GDPx](https://gdpx.semianalysis.com/)
11/01/26 -- SemiAnalysis

Private benchmark from SemiAnalysis benchmark-ifying tasks from 14 companies (206 tasks total; 14 public tasks). Domains: Chip Design, Cybersecurity, Biology, Finance, Legal, Quant Trading, RSI, Hardware Design, Material Science, Alignment Software Eng.

I thought the [Material Science](https://gdpx.semianalysis.com/domains/materials-science?partner=emulated) and [Hardware Design](https://gdpx.semianalysis.com/domains/hardware-design) examples were quite good. Any of these examples would make a fantastic standalone public benchmark. Unclear how a researcher would go about building this, though (partner with Mercor and release anonymized samples seems like the most effective path).

Finance, Software, Legal and Bio are the largest industries, but the tasks are probably a narrow subset of what that industry does. The smaller industries (chip design, cybersecurity) felt like the benchmarks were a better representation of the work that’s performed (that is, if a model hill-climbed the cybersecurity subset, it may actually eat a chunk of the cyber security industry)

Maybe an interesting thought experiment on how a lab would “hill-climb” these. They don’t feel substantively different than terminal agent + CUA + deep research. It feels like a domain-specific version.

### [Hinted Scaling Laws](https://arxiv.org/abs/2611.02270)
11/01/26 -- Suze van Adrichem, Luke Bailey, Rohith Kuditipudi, Christine Ye, Neil Band, Ahmed Ahmed, John Duchi, Percy Liang, Tatsunori Hashimoto

Make “scaling law downstream tasks” easier by generating gold answers from Claude and (1) truncating, (2) random masking, or (3) generate w/ logit mixing. This gives an $\alpha$ hint value that you can plug into the scaling law, getting non-zero perf at small scales and reasonable prediction errors at learge scales. Strong results on Marin Delphi ladder.

### [TMax v1.1](https://wai-org.com/blog/tmax-v1-1/)
11/01/26 -- Oscar Yin, Hamish Ivison

Simply improved tmax 1.0 pipeline and made TB 2.0 scores jump from 21 → 27 → 33 on Qwen 3.5 9B. Two fixes:

- (1) patched data by fixing holes in the verifier (e.g. a task could be solved in an easier but unintended way) and answer leakage (e.g. the container ships with the solution file);
- (2) infrastructure fixes
    - they used to run the sandboxes on CPUs of the nodes that were doing training, this led to resource competition and random failures. those failures would count as a “fake zero” and collapse training;
    - also other minor fixes like prebuilt task images and dropping “infra failure” rollouts while still giving 0 reward to true failed rollouts, like an agent running something that eats up all memory on the job)

They also showed that Qwen 3.5 9B could build pretty good envs (helping with the critique that this is “just” distillation from Gemini and GPT-6)

## October

### [Introducing &Tutor](https://tutor.humansand.ai/blog)
10/30/26 -- Alexis Ross, Manya Bansal

New model, &Tutor, on TutorMoments using Persimmon (the Humans& user model). Had some nice analysis on “distribution matching” (whether the model talked, showed emotions and made mistakes at the same rate that humans did). The user model is impressive, and did give a nice boost to GLM-5.3.

### [How to Loop Your Transformer: Loop Scaling, Specialization, and Parallel Inference](https://arxiv.org/abs/2610.40325)
10/29/26 -- Chanakya Ekbote, Artidoro Pagnoni, Devendra Singh Sachan, Shruti Bhosale, Mike Lewis, Maryam Fazel-Zarandi, Shashank Rajput, Sujan Kumar Gonugondla

Giant set of looped transformer ablations. Looping seems to get a 2-3x data efficiency gain depending on the design.

### [Training Foundation Models with a Single Algorithm](https://arxiv.org/abs/2610.40564)
10/29/26 -- Yuda Song, Alvin Zhang, Fahim Tajwar, Daman Arora, Jeff Schneider, Daniel Khashabi, Ruslan Salakhutdinov, J. Andrew Bagnell, Aarti Singh, Andrea Zanette

From [Rosinality](<https://x.com/rosinality/status/2116104493456900588>): Using same objective from pre-training to post-training, only changing the data.

### [bf16 Rounding Silently Discards Most RL Policy Updates: A Hidden Training-Inference Mismatch and an Unbiased One-Line Fix](https://arxiv.org/abs/2610.41073)
10/29/26 -- Andrew Gao, William Gao

From [Rosinality](<https://x.com/rosinality/status/2117165216538501149>): Updates to RL could be too small, and fp32 to bf16 downcasting could discard them, so you may need stochastic rounding.

### [Post-Training in the Open](https://openathena.ai/blog/post-training-in-the-open/)
10/29/26 -- Ben Feuer

### [How we detect frontier model misalignment](https://openai.com/index/how-we-detect-frontier-model-misalignment/)
10/29/26 -- OpenAI

### [N-gram hinted language modeling](https://brunborg.com/n-gram-hinted-lm)
10/28/26 -- Herman Brunborg

39s to 6.7s on NanoGPT by using an n-gram datastore on CPU to inject n-grams (specifically 6-gram, 10-gram, 20-gram) into layer 1, 6, 10 of transformer. Hint corpus of 37B improves val loss from ~3.7 to ~3.3. The corpus is built *while* the model is training, which I thought was interesting

### [Multi-Token Prediction Done Right](https://arxiv.org/abs/2610.38331)
10/28/26 -- Jayden Teoh

From [Rosinality](<https://x.com/rosinality/status/2116113172771774495>): Improving MTP by only keeping self-distillation of next token prediction in the loss term.

### [Agentic Backdoors via Pretraining Poisoning](https://arxiv.org/abs/2610.37741)
10/27/26 -- Xinyan Hu, Pingbang Hu, Chloe Loughridge, Xuanli He, Nicholas Carlini, Matthew Jagielski, Javier Rando, Yiming Zhang

Remote code backdoor in pretraining data. Persists even after you do a full post-train stack (SFT, DPO, RLVR).

### [Improving Data-Constrained Scaling with Hyperparameter Transfer and Ensembling](https://arxiv.org/abs/2610.37842)
10/27/26 -- Ethan Baron, Shmuel Berman, Anirudh Satheesh, Akshay Vegesna, Samip Dahal, Andrew Gordon Wilson

From [Rosinality](<https://x.com/rosinality/status/2116114187365564432>): Multi-epoch scaling with hyperparameter scaling law on LR and WD that considers repetition, and ensembling.

### [FrontierCode 2.0](https://cognition.com/blog/frontier-code-2.0)
10/27/26 -- The Cognition Team

### [Early progress on accelerating drug development with Claude](https://www.anthropic.com/research/early-progress-drug-development)
10/27/26 -- Anthropic

### [TaskNet: Building Occupational Task Inventories from Worker Interviews at Scale](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7670419)
10/26/26 -- Jennifer Wang, Andreas Haupt, Isaac Robinson, Phil Lewis, Erik Brynjolfsson, Diyi Yang

O*NET has been used quite a lot as a “taxonomy of work” in AI literature, but this covers formal roles / job titles, but doesn’t decompose the day-to-day work. TaskNet is based on interviews of 132 workers’ actual daily tasks, resulting in 2.7K task reports and a larger coverage of tasks than even scraping job listings. TaskNet can then be used to better understand how AI is effecting work, since it’s probably the case that *some subset of tasks* are highly automatable, rather than entire job roles.

### [Off-Policy RL for LLMs, Explained Visually](https://www.tylerromero.com/posts/2026-10-off-policy-rl/)
10/25/26 -- Tyler Romero

### [Your Softmax Is Broken. Here's the Fix.](https://www.youtube.com/watch?v=dYxEmKbZfr4)
10/25/26 -- Jia-Bin Huang

### [Securing our frontier model training environment](https://openai.com/index/securing-our-frontier-model-training-environment/)
10/23/26 -- OpenAI

### [Rewriting Scaling Laws for Synthetic Data with Compute and Data Constraints](https://arxiv.org/abs/2610.31867)
10/22/26 -- Nicholas Roberts, Ahmed Ahmed, Suhas Kotha, Percy Liang, Yu Wang, Alex Renda, Nitya Mani

How should you spend compute on synth rewrites vs. scaling data, in a compute-limited regime (where rewrites increase HQ data) and data-limited regime (where rewrites may help inject information into training).

### [A Fix for Softmax and Cross-Entropy](https://arxiv.org/abs/2610.31642)
10/22/26 -- Jonathan T. Barron, Dan Gnanapragasam, Michael Tschannen

From [Rosinality](<https://x.com/rosinality/status/2113584612731482220>): Fixing numerical precision problem in softmax.

### [How Thousands of GPUs Train One AI: 5 Ways They Work Together](https://www.youtube.com/watch?v=SlNxNpaNPdA)
10/22/26 -- Jia-Bin Huang

### [FrontierCS 2: A Benchmark for Computer Science R&D](https://arxiv.org/abs/2610.29932)
10/21/26 -- Qiuyang Mang, Wenhao Chai, Runyuan He, Dongruixuan Li, Zihan Zheng, Yujun He, Xuanyi Zhou, Hao Wang, Siddhant Ray, Bo Peng, Ruyi Ji, Shuo Yang, Haocheng Xi, Boru Chen, Xinyang David Han, Melissa Pan, Mayank Mishra, Boxi Yu, Sijia Liu, Kerem Akillioglu, Yi Pan, Zirui Wang, Mert Cemri, Diogo Antunes, Yichuan Wang, Aiwei Ivy Zhang, Zhenyang Chen, Qizheng Zhang, Kaiyuan Liu, Wenyuan Huang, Sherry Ruan, Shu Liu, Dacheng Li, Zerui Cheng, Zeyu Shen, Shang Zhou, Hanfei Chen, Yuzhong Zhang, Bohan Lyu, Qu Ao, Han Zheng, Chonghe Jiang, Jingzhuo Hu, Xiaokun Chen, Kunjun Li, Zhiqing Zhong, Haoye Tian, Tong Zhao, Yunzhong He, Hanchen Li, Ofir Press, Jiantao Jiao, Kunle Olukotun, Karthik R. Narasimhan, Jingbo Shang, Koushik Sen, Matei Zaharia, Alex Dimakis, Ion Stoica, Joseph E. Gonzalez, Alvin Cheung

Benchmark for reproducing 48 CS research papers by deleting the paper contributions and the code. Opus 5.5 gets 58 pass@1, most models are <30%.

### [Ampersand](https://ampersand.humansand.ai/blog/)
10/20/26 -- humans&

### [Automating ML for Science: Can Frontier Agents Climb Scientific Hills in the Wild?](https://arxiv.org/abs/2610.28763)
10/20/26 -- Ming Zhong, Stacy Li, Nicholas Carlini, Matthew Jagielski

Agent4Sci benchmark on 20 ML (auto-research) tasks. Separates systems improvements from research improvements (turns out most of auto-research is systems optimizations). Agents fail on generated novel ideas, and spend too much energy with minor optimizations.

### [Reward Misspecification Degrades Chain-of-Thought Monitorability](https://arxiv.org/abs/2610.28303)
10/20/26 -- Tianyi Lorena Yan, John Hewitt

New dataset with misspecified rewards by creating a dataset of “true rewards” and “false rewards” based on the intent of the task. Using this dataset, they find that it’s hard to detect the induced reward hacking in the CoT. The CoT continues to talk about task intent while it hacks reward. Training models to *verbalize the rewards* improves monitorability.

### [Large Flow Language Models](https://arxiv.org/abs/2610.28559)
10/20/26 -- Arnav Chavan, Chanhyuk Lee, Udbhav Bamba, Jaehoon Yoo, Seunghoon Hong, Aditi Raghunathan, Jinwoo Kim

Improved flow matching for speculative decoding with diffusion blocks

### [Train An Imaginative Agent](https://arxiv.org/abs/2610.26845)
10/19/26 -- Jiaxin Ge, Junyi Zhang, Tianning Chai, Hanjun Yoo, Chenyang Wang, Xiuyu Li, Weijia Shi, XuDong Wang, Sewon Min, Luke Zettlemoyer, Trevor Darrell, Haiwen Feng

When taking actions in an env, an *imaginative agent* first simulates the outcomes of the env, then takes actions to in the simulated env to evaluate action values. Models are trained on a joint next-token and next-env-state loss. Experiments on BAGEL (open-weight 7B omni model) and on basic game envs (Pacman, Maze, Sokoban, PushT).

### [Advancing coding in low‑resource programming languages](https://openai.com/index/low-resource-programming-languages/)
10/19/26 -- OpenAI

### [Introducing Flint](https://recursive.com/updates/introducing-recursive-flint)
10/18/26 -- Recursive

Local 40B A2.5B model, rivals Muse Glimmer on benchmarks (54% TBench 2; similar to GPT-5.1 or Claude 4.5 Sonnet). Trained from scratch with auto-research pipeline, although their auto-research details were mainly on kernel optimization and architecture design. Pareto-optimal on speed vs. perf. *My thought: One could do some interesting stuff running RL on top of this.*

### [Muse Glimmer 30B: An On-Device Agentic Model](https://arxiv.org/abs/2610.24628)
10/17/26 -- Arash Ebrahim Abtahizadeh, Muna Aghamelu, Adil Ahmed, Juan C. Angeles Acuna, Alexis Audran-Reiss, Asaf Avrahamy, Yoram Bachrach, Can Balioglu, Amar Budhiraja, Onur Çelebi, Gaurav Chaurasia, Joy Chen, Lynn Cherif, Lucia Cipolina-Kun, Gal Cohen, Timothée Darcet, Beto de Paola, Digant Desai, Sam Devlin, Derek Dunfield, Ivan Evtimov, Maryam Fazel-Zarandi, Rob Fergus, Jean-Christophe Gagnon-Audet, Grant Gardner, Bhavul Gauri, Paris Giampouras, Sujan Kumar Gonugondla, Antoine Grosnit, Young Han, Michael Hassid, Monuril Islam, Masoud Jalili Sabet, Songhao Jia, Narine Kokhlikyan, Svetlana Kurtsman, Sandra Lefdal, Chee Hau Leow, Noam Levi, Mike Lewis, Sanae Lotfi, Xiyang Luo, Despoina Magka, Saeed Mahloujifar, Neal Mangaokar, Ishita Mediratta, Alexander H. Miller, Hela Momand, Saba Nazir, Kelvin Niu, Mattia Opper, Parth Pathak, Alberto Pepe, Danielle Pintz, Mikhail Plekhanov, Sidhartha Reddy Potu, Anton Protopopov, Shengyi Qian, Shashank Rajput, Joseph Rocca, Scott Roy, Luca Sbordone, Amin Shakeri, Tatiana Shavrina, Michael Shvartsman, Ruan Silva, Anya Sims, Eric Michael Smith, Hugo Touvron, Mabel Ubong, Isabel Urrego, Yanzheng Xiang, Zhiyuan Yao, Alex Yarmula, He Ye, Jade Yu, Luke Zettlemoyer, Arman Zharmagambetov, Perpetua Fathima Ahlijah, Tremo Ahmed, Enrique Alfonseca, Pedram Bashiri, Nikolay Bashlykov, Amine Benhalloum, Aaron Berman, Rohith Bhatia, Siddharth Bhattacharya, Prashant Bhende, Chloe Bi, Shuchao Bi, Clement Anthonioz Blanc, Allen Bolourchi, Iva Simon-Bubalo, Pere-Lluís Huguet Cabot, Andrea Caciolai, Erica Cai, Xiang Tony Cao, Yue Cao, Andrew Caples, Jinzhao Chang, Lele Chen, Moya Chen, Weijie Chen, Wenhu Chen, Xiaobai Chen, Yinyin Chen, Zhengxing Chen, Wei Cheng, Pavel Chikulaev, Edward Chou, Sy Choudhury, Brian Clerkin, Marta R. Costa-jussà, Hanjun Dai, Curtis Davis, Myra Deng, Tiffany Siqi Deng, Dujian Ding, Hantian Ding, Shuangrui Ding, Jesse Dodge, Carl Domond, Shweta Doshi, Shirin Eghtesadi, Faith Eischen, Athyu Eleti, Jordi Armengol-Estape, Alex Fabbri, Han Fang, Paula Farani, Aiman Farooq, Darius Feher, Christoph Feichtenhofer, Amanda Felix, Romain Froger, Carl Chengyan Fu, Sean Gahagan, Yifan Gao, Itai Gat, Jannes Gladrow, Akashdeep Goel, Ahuva Goldstand, Bo He, David Heineman, Dylan Herman, Irene Hjelt, Joonas Hjelt, Alexander Holz, Rui Hou, Annie Hu, Yuan-Ting Hu, Bernie Huang, Jing Huang, Kun Huang, Ashley Hunter, Srinivasan Iyer, Somya Jain, Bei Jia, Michael Jiang, Song Jiang, Wenwen Jiang, Lin Jin, Jacob Kahn, Melanie Kambadur, Yingxin Kang, Justine Kao, Stephane Kasriel, Hossein Kavianihamedani, Madian Khabsa, Ameya Khandekar, Yash Khare, Gefen Kohavi, Kavya Kopparapu, Praveen Krishnan, Venu Kuchibhotla, Ananya Kumar, Leona Lan, Jack Lanchantin, Hunter Lang, Nikolay Pavlovich Laptev, Yuanzhi Li, Yunlu Li, Asad Liaqat, Johnson Lin, Runwei Lin, Zhichao Lin, Shaun Lindsay, Yaron Lipman, Frederick Liu, Mengchen Liu, Qiang Liu, Yinghai Lu, Yujie Lu, Christopher Luc, Faye Ma, Pingchuan Ma, Tengyu Ma, Wufei Ma, Xiaodong Ma, Damir Maksyutov, Josh Malone, Udeep Manchanda, Thomas Mann, Kalyani Marathe, Akhil Mathur, Roberto-Rafael Maura-Rivero, Ruslan Mavlyutov, Thomas Mesnard, Gregoire Mialon, Julian Michael, Sagar Miglani, Todor Mihaylov, Naureen Mitha, Archi Mitra, Leo Mok, Naila Murray, Muthukumaravel Muthuraman, Mergen Nachin, Nese Demir Nalci, Saaketh Narayan, Alyssa Newcomb, Peter Ney, Joycelyn Ng, Devin Norder, Maxwell Nye, Rajvardhan Oak, Cody Ohlsen, Artidoro Pagnoni, Yi Pan, Nilesh Pandey, Guan Pang, Richard Yuanzhe Pang, Mahesh Pasupuleti, Parth Patel, Yash Patel, Vladan Petrovic, Leslie St. Pierre, Norman Ponte, Yundi Qian, Zengyi Qin, Jack Rae, Ramya Raghavendra, Emmanuel Ramirez, Nikhila Ravi, Hongyu Ren, Riandy Riandy, Harrison Rudolph, Kalyan Saladi, Eduardo Sánchez, Karthik Abinav Sankararaman, Alan Schelten, Thomas Scialom, Aman Shankar, Paresh Shenoy, Alana Shine, Hamid Shojanazeri, Mitesh Kumar Singh, Pawan Sisodiya, Ali Sol, Sten Sootla, DiJia Su, Suraj Subramanian, Brian Sun, Tony Sun, Zhiqing Sun, Natacha Supper, Jason Talpalar, Ellen Xiaoqing Tan, Liang Tan, Buğra Tekin, Jean-Christophe Testud, Parth Thakkar, Joseph Tighe, Ty Toledano, T Tse, Igor Tufanov, Alex Vaughan, Josh Walters, Alex Wang, Bethany Wang, Meng Wang, Rocky Wang, Weiyue Wang, Xiaolan Wang, Xin Wang, Zijian Wang, Bram Wasti, Quentin Wellens, Yeming Wen, Mary Williamson, Yuncheng Wu, Fei Xia, Tian Xie, Anlu Xing, David Xu, Jacob Xu, Puxin Xu, Zheng Xu, Shen Yan, Megan Yang, Yining Yang, Nick Yannopoulos, Kevin Yao, Michihiro Yasunaga, Haoxuan You, Michael You, Dingli Yu, Tianhe Yu, Yue Yu, Summer Yue, Xiang Yue, Shuwei Zeng, Hanwen Zha, Chen Zhang, Fred Zhang, Hongming Zhang, Kaiyu Zhang, Meng Zhang, Mingyang Zhang, Yi Zhang, Shengjia Zhao, Chao Zhou, Claire Zhou, Shuyan Zhou, Yanjun Zhou, Yaxuan Zhou, Jiacheng Zhu, Rosalie Zhu, Yun Zhu

### [deepseek-ai/DeepInfer](https://github.com/deepseek-ai/DeepInfer)
10/16/26 -- DeepSeek-AI

### [How employment is changing at Anthropic](https://www.anthropic.com/research/employment-at-anthropic)
10/16/26 -- Nathan Wilmers, Regina Catipon, Maxim Massenkoff, Peter McCrory

### [Working at the frontier shapes expectations for the future](https://www.anthropic.com/research/expectations-for-the-future)
10/16/26 -- Anthropic Economics

### [Frontier Pre-training at Microsoft AI](https://microsoft.ai/news/frontier-pre-training-at-microsoft-ai/)
10/15/26 -- The Microsoft AI Team

MAI 2 Pretrain run.

- Innovations over MAI 1:
    - Simulated epoching for scaling ladders - Simulated epoching is simple in that it repeats sources relative to the full. run (so if a source would have been repeated 8x at 50T toks, they force it to be repeated 8x at whatever 100B ladder run)
        - Requires fixed TPP (if you do not fix TPP, you favor under-regularized architectures)
    - “empirical hyperparameter scaling laws” ~~(I assume some hparam transfer, muP like thing?)~~
        - they actually have lots of details on this. they sweep $(\text{LR}, \text{LR} \times \text{WD})$ at small ladder scales with varying TPP, then fit curves to extrapolate to larger scales. They do the same with dropout.
        - the resulting training curve had no spikes
    - Better MoE / Muon implementation
        - MoE
            - Finer-grained experts increased per-expert overhead. So, less experts = better MFU
            - Dynamic routing increased memory fragmentation in cases of rare extreme expert load impalances
                - They used a “overflow” method. Basically, each MoE has a fixed number of tokens it can process. If more tokens get sent than it can process, it processes it in a “round 2”. Round 2 is setup s.t. the experts can use the entire device to process tokens (so if a device holds 8 experts, in round 2 maybe only 2 of those experts need a second round to process tokens)
        - Muon
            - Mostly involved speeding up the Newton-Schulz step (which requires several iterative matmuls) and better communication-computation overlape
    - Activation gradient clipping
        - gradient clipping also allows you to find bad (typically poorly formatted) data!
    - Vision data in pretraining
    - 16k GB200s for 38 days. 21% MFU
    - 1T A35B at 30T toks → 2.8T A80B at 50T toks
- Ladder is ~4-10x more compute efficient than DeepSeek v4 Pro Base (depending on which eval you look at)
    - *this claim does ignore the inference-time optimizations. it could be worth paying at pretrain time for a cheaper model at inference*

### [Priming Base Models for Agentic Post-Training: An Open Midtraining Recipe](https://arxiv.org/abs/2610.22019)
10/15/26 -- Soumye Singhal, Joseph Jennings, Ka Shun Shum, Alexander Bukharin, Khushi Bhardwaj, Zirui Liu, Venkat Srinivasan, Jonathan Li, Yash Jain, Kezhi Kong, Markus Kliegl, Olivier Delalleau, Sanjeev Satheesh, Mostofa Patwary

Nice details on a code-heavy midtrain mix for agents

### [Harness-Delta Attribution: Dissecting Gains From Harness Evolution](https://arxiv.org/abs/2610.22466)
10/15/26 -- Wenxuan Ding, Qin Lu, Changlong Yu, Sha Li, Shuowei Jin, Xin Liu, Zhenyu Shi, Greg Durrett

Harness optimization methods (like Meta-Harness) will often overfit to benchmark artifacts. They have an “attribution” method which shows how much of the gain is from generalization vs. overfitting. Across 21 settings, the harness optimization improvements are 54% from overfitting and 14% from test-time scaling (leaving 32% real improvement)

### [Muse Spark Open](https://research.meta.ai/blog/muse-spark-open)
10/15/26 -- Meta

### [There Is No Post-Training Data Commons](https://openathena.ai/blog/there-is-no-posttraining-data-commons/)
10/15/26 -- David Hall

### [The COUNT: Counting N-grams Unlocks Scaling on Host Memory and Training-Free Adaptation](https://arxiv.org/abs/2610.20456)
10/14/26 -- Ian Magnusson, Noah A. Smith, Pang Wei Koh

### [Into the Unknown: Benchmarking AI agents on open scientific research problems](https://arxiv.org/abs/2610.19159)
10/13/26 -- Seungone Kim, Jiayi Geng, Young-Jun Lee, Bo Liu, Juyoung Suk, Nicholas Lubbers, Mitchell Wood, Marcus Noack, Yong-Xin Yao, Yuan Shi, Roxana Bujack, Cristina Garcia Cardona, Austin Rodriguez, Ilon Joseph, Woojin Cho, Zora Zhiruo Wang, Chuanyang Jin, Ian Wu, Apurva Gandhi, Tianjian Li, Weiwei Sun, Carolin Lawrence, Kiril Gashteovski, Dongyeop Kang, Jay Shin, Akari Asai, Graham Neubig, Sean Welleck

### [Training Models Too Big for One GPU](https://www.youtube.com/watch?v=nx5yfCa4W98)
10/13/26 -- Jia-Bin Huang

### [Redesigning source control at Anthropic](https://www.anthropic.com/research/redesigning-source-control)
10/13/26 -- Nick G., S.G., R.K., Dan C., Garrett H., Ben L., Colin M., Joe P.

### [Scaling Multi-Agent Intelligence with Substrate-Centric Coordination](https://arxiv.org/abs/2610.16120)
10/12/26 -- Zhenting Qi, Zhuokai Zhao, Rulin Shao, Kerem Oktar, Zhiyuan Yao, Himabindu Lakkaraju, Wen-tau Yih, Ansong Ni, Bhargavi Paranjape, Yilun Du

A shared message board for agent swarms. Agents publish, search and can reference past messages, which leads to less garbage new agents have to sift through to understand what the others are doing.

### [Introducing BenchCAD 2.0](https://benchcad.com/blog/benchcad-2)
10/12/26 -- Haozhe Zhang, Zhenchuan Sun, Miaomiao Chen, Zijian Guo, Binqing Wang, Yang Zou, Ziwen Jiang, Jiashun Wu, Jiusong Zhou, Koven Yu, Ming Yin, Yuliang Guo, Quanjin Li, Kaichen Liu, Yehong Chen, Chengyan Ni, Qiwei Lai, Yuanqing Song, Luxia Yu, Xiaohao Sun, Hanjie Chen

### [Apertus 1.5: From Open Text Models to Open Multimodal Reasoners](https://arxiv.org/abs/2610.15542)
10/11/26 -- Project Apertus, Yixuan Xu, Yassine Turki, Vinko Sabolčec, Valentina Pyatkin, Tommy Chu, Sven Najem-Meyer, Sean F. Carroll, Robert Smith, Raphael Kreft, Oscar Alessandro Tazza, Oleg Lavrovsky, Nicola Irmiger, Matteo Santelmo, Marian Schneider, Juan García Giraldo, Hanna Yukhymenko, Eduard Ďurech, Davit Melikidze, Dani Tamayo, Bettina Messmer, Aryan Ahadinia, Anunay Yadav, Allen Huang, Ahmad Fraij, Alessandro Bombarda, Alex Padula, Alexander Hägele, Alexander Sternfeld, Anna Hedström, Anna Kosovskaia, Arthur Wuhrmann, Arundhati Balasubramaniam, Badr Al Mahouri, Barna Pasztor, Bartosz Szostakiewicz, Bich Ngoc Doan, Bryan Schmid, Burak Sezen, Camille Challier, Clément Charmillot, Dana Shayakhmetova, Daniel Perruchoud, David Brüggemann, David Isztl, Elia Palme, Emma Anastassova, Fabian Bösch, Faruk Zahiragić, Fawzi Roberto Mohamed, Fiona Panicali, Florian Kolly, Flynn Guerra, Francesco Monti, Frederike Lübeck, Gennaro Oliva, Haofeng Yang, Haoliang Shang, Helen El Khoury, Henrique Mendonça, Jannis Vamvas, Jérome Landolt, Jessica Lam, Jingchun Xiao, Jonathan Coles, Joshua Oyebanji, Khanh Nguyen, Konstantinos Pitas, Lasse B. Strand, Li Mi, Loïc Deslarzes, Lorenzo Baggi, Lorenzo Noci, Luca Baumann, Luca Sartori, Lukas Drescher, Marco De Negri, Marco Passerini, Mark Klein, Marko Stojanovic, Martin Majsec, Matin Ansaripour, Mattea Busato, Mauro Pellonara, Max Neuwinger, Michael Graber, Michal Tešnar, Michelle Wastl, Miguel Gila, Mikolaj Boronski, Morgane Magnin, Moritz Reihs, Mukhammadali Sayfiddinov, Nathan Ranchin, Nicolas Cuveillier, Oscar Wohlfahrt, Qianqian Zou, Rada Kamysheva, Rita Sevastjanova, Roman Machacek, Sebastian Keller, Simon Matrenok, Simon Pierre, Stefano Schuppli, Suei-Wen Chen, Szabina Horváth-Mikulas, Taliesin Perez, Thilo Spinner, Thomas Kleine Buening, Tim Robinson, Tymoteusz Kwiecinski, Vilém Zouhar, Vinzenz Thoma, Xiaozhe Yao, Yannick Metz, Yuhei Fukuhara, Yusif Askari, Zixuan Chen, Alexander Ilic, Ana Klimovic, Andreas Krause, Andrei Kucharavy, Elliott Ash, Joost VandeVondele, Martin Rajman, Mennatallah El-Assady, Thomas Schulthess, Timo Kehrer, Torsten Hoefler, Antoine Bosselut, Martin Jaggi, Imanol Schlag

### [Scaling Repeated-Data Pretraining: Batch Size, Regularization, and GPU-Time Tradeoffs](https://arxiv.org/abs/2610.15965)
10/11/26 -- Sewon Min

From [Rosinality](<https://x.com/rosinality/status/2110282799496466571>): Dealing with data repetition, one of the most interesting issues in pretraining. For this case maybe old deep learning wisdom like small batch sizes could be useful.

### [Scaling Laws for Multimodal Data Mixtures](https://arxiv.org/abs/2610.14423)
10/10/26 -- Aditi Khandelwal, Ayush K. Tarun, Yixuan Xu, Imanol Schlag, Golnoosh Farnadi, Siva Reddy, Luke Zettlemoyer, Antoine Bosselut

Train MoEs from 457M to 8.3B param on up to 150B toks. Studies how to mix / upsample modalities. Findings: (1) compute-optimal TPP is different between modalities (audio benefits from lower TPP, text/vision require a similar higher TPP), (2) repeating vision/audio beyond 2 epochs yields little benefit, (3) vision hurts audio, while audio doesn’t change text or vision.

### [The Case for a ‘Normal’ A.I. Future · Arvind Narayanan](https://www.youtube.com/watch?v=PoDop1H64-s)
10/09/26 -- Ezra Klein

### [MiMo-V2.6: Scaling Reinforcement Learning Towards Self-Improvement](https://arxiv.org/abs/2610.11959)
10/08/26 -- Core Team, Zongming Qiao, Ziyue Hua, Zirui Ou, Zihao Yue, Zihan Jiang, Zhuo Huang, Zhiyang Chen, Zhixian Zheng, Zhipeng Xu, Zhengrui Ma, Yuyang Hu, Yuhang Dong, Yuechen Zhang, Yudong Wang, Yuanxin Liu, Yixin Yang, Yishuo Cai, Yikai Zhao, Yihan Yan, Yifan Zhang, Yifan Song, Xiyu Wei, Xing Zhang, Xin Zhang, Xiaoqian Liu, Xiaodong Ji, Xiangwei Deng, Xueyu Guo, Wenhan Ma, Weimin Xiong, Weikun Wang, Weiji Zhuang, Shuo Liu, Shuhuai Ren, Shuhao Gu, Shimao Chen, Shijie Cao, Shihua Yu, Shicheng Li, Shengjie Zhou, Shaolei Zhang, Rang Li, Qiying Wang, Qingkai Fang, Qianli Chen, Minzheng Wang, Liwen Wang, Linli Yao, Linghao Zhang, Liangyu Cheng, Liang Zhao, Lei Li, Jinhao Dong, Jinyu Xiang, Jianyu Wei, Jiangshan Duo, Huaqiu Liu, Huanjie Fan, Hongyi Guan, Hongshen Xu, Hao Tian, Hanyu Li, Hailin Zhang, Gang Wang, Fuli Luo, Feng Wei, Dong Zhang, Dawei Zhu, Chiheng Lou, Chenhong He, Chenhao He, Chenghua Liu, Bowen Ye, Bowen Shen, Boshen Xu, Bo Yang, Bingquan Xia, Bangjun Xiao, Baixuan Xu, Zhouxiang Mao, Zhiyang Zhang, Zhixiang Xu, Zhenru Lin, Zhengju Tang, Zhaojun Huang, Yuzhe Weng, Yuxing Xiang, Yuxiao Li, Yuheng Yang, Yuhang Wang, Yuchen Liu, Yuanyuan Tian, Yuanliang Dong, Yu Cheng, Yongzhe He, Yongshun Liang, Yong Wang, Yiyan Wang, Yitian Gong, Yijie Zhang, Yanshu Xin, Xun Zhang, Xingjian Zhao, Wenyu Yang, Wenshan Huang, Wenhao Li, Tingwei Huang, Tianyu Yu, Tianyang Lu, Taoyu Yang, Sinan Du, Shutong Tian, Shulin Du, Shengfan Wang, Shanchuan Fang, Qihao Zhang, Qibin Yang, Qian Yu, Qian Tu, Pengrong Xie, Peipei Wang, Peidian Li, Minkun Guo, Mingchen Shao, Luohan Gao, Lijie Wang, Liang Shi, Kaiqi Chen, Kaiming Liu, Kaifei Wang, Kai Yang, Jinlong Xue, Jiechen Zhang, Jiaxuan Liu, Hongxu An, Hao Peng, Hanglong Lü, Guonan Wang, Feiyu Yang, Fanyu Cao, Fangyue Liu, Fan Cui, Cong Wang, Chun Chen, Chenxu Bai, Chengxuan Zhu, Chenghua Wang, Boyi Zeng

### [Before They Can Solve: Predicting Post-Training Coding-Agent Performance from Base Models](https://arxiv.org/abs/2610.10478)
10/07/26 -- Tan Yu, Alexander Bukharin, Khushi Bhardwaj, Jennifer Williams, Zirui Liu, Jonathan Lingjie Li, Soumye Singhal, Joseph Jennings, Sanjeev Satheesh, Yash Jain, Ashish Vaswani, Venkat Krishna Srinivasan, Matthew Papakipos, Hyunwoo Kim, Jian Zhang, Oleksii Kuchaiev, Markus Kliegl, Mostofa Patwary, Mohammad Shoeybi, Bryan Catanzaro, Jonathan Cohen, Jiantao Jiao

Only compute BPB on the “decisive step” of agent traces (the step in the agent trace where unit tests switch from fail → pass). Leads to better rank correlation on agent tasks before and after SFT (83% → 92% decision accuracy). They also ablated two other ideas: (2) “patch MCQ” where they computed logprobs on correct vs. incorrect traces, similar to how we do RC-format QA; (3) “prefix-conditioned pass@K” where they re-run the benchmark using prefixes.

### [Shared Geometry As A Rosetta Stone: Cross-Modal Alignment Without Paired Data](https://arxiv.org/abs/2610.09411)
10/07/26 -- Dominik Schnaus, Thomas Dagès, Daniel Cremers, Xi Wang, Phillip Isola

Instead of needing paired vision-language data, you can compute similarity between a disjoint set of vision/text embeddings, creating unlabeled paired data. Training on this works only slightly worse than training on paired data.

### [Two-Thirds of MiMo v2.6's Coding Tasks Leak the Answer. Are Models That Exploit This Misbehaving?](https://www.vals.ai/research/mimo-reward-hacking)
10/07/26 -- Oliver Chen, Anthony Ozerov

### [The Best Optimizer Depends on Batch Size](https://arxiv.org/abs/2610.08975)
10/06/26 -- Xingyu Dang, Kaiyue Wen, Sadhika Malladi

From [Rosinality](<https://x.com/rosinality/status/2108109629410759015>): Practically, how well the optimizers utilize large batches is one of their most important characteristics.

### [Base Models Can Reason By Taking a Cue From Training Data](https://arxiv.org/abs/2610.06851)
10/05/26 -- Sophie L. Wang, Amil Dravid, Rulin Shao, Kevin Farhat, Sewon Min, Alexei A. Efros

Adding “cues” to the base model’s prompt improves eval (Adding `.\n\nOkay` to Olmo 3 7B improves MATH p@1 42% → 78% (similar to [s1](https://arxiv.org/abs/2501.19393)); Adding `_Alright,` improves Qwen 3 from 72% → 87%). RL makes these cues more likely. Finally, they perform a causal intervention on pretraining data: they change arbitrary words (like `\n\nOkay` → `chicken`) to cues, and show the same reasoning behavior occurs. *My opinion: neat but expected? The data mix has reasoning traces, many of them start with `\n\nOkay`, so it sorta does a control token thing. The Master's student who wrote it has been doing some impressive work.*

### [GitSwarm: Decentralized Compounding Inference](https://arxiv.org/abs/2610.04862)
10/04/26 -- Vedant Shah, Ankur Samanta, Paras Dahal, Mikhail Plekhanov, Carole-Jean Wu, Scott Yih, Remi Munos, Rob Fergus, Jakob Foerster, Ruslan Salakhutdinov, Sanjeev Arora, Jason Weston, Aaron Courville, Anirudh Goyal

Git-like interface for agent swarms, where agents work on a shared solution which they can fork, rebase, commit, etc. Improves on IMOProofBench-Advanced, ProgramBench, 3 research tasks (optimize a Residual Matrix Transformer, Looped Transformer, NanoChat)

### [Language Models that Play Chess and Explain Their Moves](https://arxiv.org/abs/2610.03695)
10/02/26 -- Adithya Bhaskar, Jeffrey Cheng, Danqi Chen

Chess engines don’t explain why they made moves. But now we have reasoning LLMs! And they can explain their moves! They train a model to play at the grandmaster level (better than Gemini, Sol) *and* explain its moves in an easy-to-understand and faithful way. <u>Good demonstration of reasoning capabilities + explainability inductive biases</u>.

### [From Sampling to Reinforce](https://srush.github.io/sampling-to-reinforce/)
10/01/26 -- Alexander Rush

A nice presentation of the idea. I did not find this to be a trivial read.

### [Claude-shaped science](https://www.anthropic.com/research/claude-shaped-science)
10/01/26 -- Matthew Schwartz

## September

### [Trust the Critic More](https://arxiv.org/abs/2609.39247)
09/30/26 -- Kaiyue Wen, Luke Bailey, Arvind Mahankali, Tengyu Ma

Bringing back actor-critic methods to RL training.

They learn a critic by (1) initializing randomly, (2) doing some rollouts from student to see what the reward would be, (3) train the critic to predict what the eventual *group* reward will be based on the student rollouts that have been done so far in training, (4) use the critic to train the student (by doing things like chopping off partial rollouts and assigning reward).

Because you can get a huge chunk of compute savings by ending low variance outputs early (it’s fairly easy to predict whether all solutions will be correct or incorrect to a problem), this seems to work nicely

2x compute speedup compared to GRPO on a proof RL setup

### [Initialization Improves LLM-Driven Discovery](https://arxiv.org/abs/2610.00707)
09/30/26 -- Mansi Sakarvadia, Marco Ciccone, Colin Raffel

Really nice toy experiments for LLM-based discovery

### [PivotOPD: Learning to Recover from Pivotal Mistakes in Multi-Turn Agents](https://arxiv.org/abs/2609.40285)
09/30/26 -- Yinghui He, Yapei Chang, Khushi Bhardwaj, Daniele Molinari, Tugrul Konuk, Jan Kautz, Ali Hatamizadeh

OPD with only pivot tokens

### [How Much Is an AI Token Worth? Scaling Laws for Wild AI-Generated Web Text](https://arxiv.org/abs/2609.40295)
09/30/26 -- Jenna Russell, Ben Glickenhaus, Katherine Thai, John Wieting, Mohit Iyyer, Max Spero, Bradley Emi

From [Rosinality](<https://x.com/rosinality/status/2105579631361339839>): Would it be better to filter out AI generated tokens for pretraining?

### [DeepSeek Splits the Transformer in Two. Here’s Why.](https://www.youtube.com/watch?v=qkngB1Q46CY)
09/30/26 -- Jia-Bin Huang

### [Context Language Models](https://arxiv.org/abs/2609.37725)
09/29/26 -- Rulin Shao, Shannon Zejiang Shen, Junjie Oscar Yin, Yuetai Li, Minheng Wang, Hamish Ivison, Radha Poovendran, Nathan Lambert, Teng Xiao, Mike Lewis, Wen-tau Yih, Luke Zettlemoyer, Pang Wei Koh

Agent harness that allows editing across context. Exension of Mini-SWE-Agent. 

Clearly improves “discovery” tasks (Erdos problems). Mixed results on BrowseComp and TerminalBench. They build a LiveContextBench and show it’s SOTA on that.

### [Can Agents Design Libraries for Agents?](https://arxiv.org/abs/2609.36730)
09/29/26 -- Gabriel Orlanski, Alex L. Zhang, Avi Trost, Vincent Sunn Chen, Frederic Sala, Aws Albarghouthi, Ludwig Schmidt

Neat task: whether agents design coding libraries useful for other agents. requires properties like low cost, low complexity, high usability

### [EasyPPO: Stabilizing the Critic Is Key](https://arxiv.org/abs/2609.36802)
09/29/26 -- Xuanyi Zhou, Qiuyang Mang, Huanzhi Mao, Dacheng Li, Wenhao Chai, Mayank Mishra, Yichuan Wang, Karthik Narasimhan, Alvin Cheung, Joseph E. Gonzalez

### [FP64 Is All You Want, INT8 Is All You Need, FP4/6/8 Is All You Have](https://arxiv.org/abs/2609.37693)
09/29/26 -- Pratyai Mazumder, Alexandru Calotoiu, Torsten Hoefler

### [A.I. ‘Makes Nuclear Weapons Look Like Nothing’ · Bill Gates](https://www.youtube.com/watch?v=A_156w0aYtU)
09/29/26 -- Ezra Klein

### [Suffix Cache Reuse Explained](https://wai-org.com/blog/clm/)
09/28/26 -- Rulin Shao, Oscar Yin

### [Self-Play Pretraining with Zero Data](https://arxiv.org/abs/2609.30063)
09/24/26 -- Aditya Cowsik, Kfir Dolev, Michael Y. Li, G. Bruno De Luca, Nourya Cohen, Noah D. Goodman, Yoav Levine

Remember PCFG and pre-pretraining? Pre-pretraining uses synth grammars to bake in basic priors about language (copying, recursion). This paper tries to learn a better pre-pretraining stage. It does so by training a “generator” model optimized with RL that tries to generate helpful synth data. <u>PCFGs are still better for text</u>, but their method works better on images/audio. Follows a nice line of work from Stanford (e.g. DPG, self-play with self-guidance) that uses RL for synth data curation.

### [Introducing MentalHealthBench](https://openai.com/index/introducing-mentalhealthbench/)
09/23/26 -- OpenAI

### [CS 329Z: Engineering AI Agents](https://cs329z.stanford.edu/)
09/23/26 -- Diyi Yang, Michael Ryan, John Yang

### [Simile · Joon Sung Park](https://www.youtube.com/watch?v=U1gIge5Qm0s)
09/23/26 -- FYSK

### [Core Automation · Jerry Tworek](https://www.youtube.com/watch?v=UjaBM_M5QqI)
09/23/26 -- FYSK

### [Introducing MiMo-V2.6 series](https://mimo.xiaomi.com/mimo-v2-6)
09/22/26 -- Xiaomi MiMo

### [Introducing Claude Opus 5.5](https://www.anthropic.com/claude-opus-5-5)
09/22/26 -- Anthropic

### [Introducing HLE-Diamond](https://lastexam.ai/blog/hle-diamond)
09/22/26 -- Center for AI Safety, Scale AI

### [CS 312: Deep Learning Alchemy](https://deep-learning-alchemy.github.io/)
09/22/26 -- Tatsunori Hashimoto, Suhas Kotha

### [Emergent Collusion in Long-Horizon LLM Agent Interaction](https://arxiv.org/abs/2609.24967)
09/21/26 -- Xinrui Shi, Yanzhe Zhang, Diyi Yang

### [Spectral Data Valuation: What Data Teaches in the Model’s Information Geometry](https://openreview.net/forum?id=tw9P0Tb84O)
09/18/26

### [DeepSeek-V4.1-Flash: Pushing the Limits of KV Cache Compression](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf)
09/17/26 -- DeepSeek-AI, Anyi Xu, B. Li, Bangcai Lin, Bing Xue, BingCheng Xian, Bingzheng Xu, Bochao Wu, Bowei Zhang, Boyi Deng, C. C. Yu, Chao Jin, Chaofan Lin, Chen Dong, Chenbing Wang, Chenfan Feng, Chengda Lu, Chenggang Zhao, Chengqi Deng, Chengyuan Zhang, Chenhao Xu, Chenqi Zhao, Chenze Shao, Chuhao Wang, Chuqi Zhang, Damai Dai, Dejian Yang, Deli Chen, Di Huang, Di Wu, Donghao Li, Erhang Li, Eric Fu, F. Zhou, Fangwei Zhou, Fangyun Lin, Fangzhou Yuan, Feiyu Xia, Fucong Dai, Guangbo Hao, Guanglin Li, Guanting Chen, Guoai Cao, Guofan Fan, Guolai Meng, Guowei Li, Haichuan Zhang, Haiyang Ma, Haiyang Shen, Han Li, Han Yu, Han Zhang, Hangyuan Deng, Hanwei Xu, Hanxiang Xu, Hanxun Zhong, Hao Guo, Hao Jiang, Hao Li, Hao Qin, Haodong Wen, Haofen Liang, Haofeng Huang, Haohua Liu, Haoling Zhang, Haoming Luo, Haoran Yang, Haotian Xu, Haotian Yuan, Haoting Huang, Haowen Luo, Haoyang Cai, Haoyu Chen, Haozhe Ji, Hengran Zhang, Hengrui Wang, Hengxu Wu, Honghui Ding, Hongxuan Tang, Huadong Wang, Huanqi Cao, Huazuo Gao, Hui Qu, Hui Zeng, J. Yang, J. H. Jin, J. H. Zhang, J. X. Zou, Jia Yu, Jiahui Zhou, Jiajun Chen, Jialiang Huang, Jialin Zhao, Jiamin Tang, Jian Zhou, Jianan Tong, Jianwen Li, Jiaqi Zhu, Jiarui Wang, Jiasheng Ye, Jiashi Li, Jiaxin Xu, Jiaying Ding, Jibai Lu, Jiewen Hu, Jin Yan, Jincheng Zhai, Jingchang Chen, Jingcheng Hu, Jingli Zhou, Jingsheng Xu, Jingting Xiang, Jingyan Yun, Jingyang Yuan, Jingyuan Cheng, Jinhua Zhu, Jinpeng Wang, Jinyi Chen, Jinyi Hu, Jiping Yu, Jueliang Guo, Junbo Pei, Junbo Sun, Junguang Jiang, Junjie Qiu, Junkang Zhou, Junqi Liu, Junren Li, Junxian Li, Junxiao Song, Junyi Guo, Kai Dong, Kaifeng Chen, Kaige Gao, Kang Guan, Kangdong Yuan, Ke Hong, Ke Xu, Kefan Zhao, Kexin Ji, Kexin Zhang, Kexing Zhou, Kuai Yu, Lan Zhang, Lean Wang, Lecong Zhang, Lei Wang, Letian Gao, Liang Zhao, Liansheng Xu, Lihua Guo, Lingxiao Luo, Lingyue Fu, Litao Deng, Litong Wang, Liyue Zhang, Longhao Chen, Lu Chen, Luotian Huang, Luyao Ma, Luyao Wang, M. S. Di, Max Mei, Menghao Ye, Miao Cui, Mingchuan Zhang, Minghua Zhang, Minghui Tang, Mingjing Zhang, Mingqi Wei, Mingshu Chen, Mingxing Liu, Mingxu Zhou, Mingyu Xu, Mingyu Yang, Mingze Wang, Muyang Chen, Ni Shentu, Ning Wang, Niufang Ning, Panpan Huang, Peixin Cong, Peiyi Wang, Peiyuan Xin, Pengfei Ren, Pengfei Yan, Pengle Zhang, Qi Kang, Qi Tang, Qiancheng Wang, Qiang Li, Qihao Zhu, Qingyang Li, Qinyu Chen, Qiushi Du, Qizhou Guo, Rongxian Xu, Rui Ding, Rui Hu, Rui Tian, Rui Yu, Ruidong Zhu, Ruifan Xu, Ruihan Yang, Ruihang Xia, Ruijie Lu, Ruilin Geng, Ruipeng Hong, Ruiqi Ge, Ruisong Zhang, Ruize Sun, Ruizhe Pan, Runji Wang, Runqian Chen, Runxin Xu, Ruohong Tian, Ruomeng Shen, Ruoyu Zhang, Ryan X., S. H. Liu, Shanghao Lu, Shangyan Zhou, Shanhuang Chen, Shaofei Cai, Shaoheng Nie, Shaoyuan Chen, Shengding Hu, Shengkai Lin, Shengwen Ran, Shengyu Liu, Shengyuan Jia, Shi Bai, Shi Feng, Shicheng Xu, Shichun Liu, Shiqiang Hu, Shirong Ma, Shiyu Wang, Shiyuan Feng, Shufan Gong, Shuhan Lin, Shuiping Yu, Shunfeng Zhou, Shuo Yang, Shuomeng Wang, Shuting Guo, Shuting Pan, Shuying Yu, Sinuo Cao, Siyi Lin, Sizhe Chen, Songyang Chen, Songyang Zhou, Tao Ni, Tao Yun, Tian Jin, Tian Pei, Tian Ye, Tianle Lin, Tianran Ji, Tianyi Cui, Tianyuan Yue, Tingting Yu, Tongrui Xiong, Wangding Zeng, Wei Liu, Wei Zhang, Weibin Xu, Weihao Zeng, Weilin Zhao, Wen Liu, Wenfeng Liang, Wenjie Pang, Wenjing Luo, Wenjing Yao, Wenjun Gao, Wenkai Shao, Wenkai Yang, Wenli Zhang, Wenlu Wang, Wenlve Huang, Wenqian Yan, Wentao Zhang, Xi Gao, Xiang He, Xiang Li, Xiangli Li, Xiangwen Wang, Xiangying Zhang, Xiankui Wei, Xiao Bi, Xiaodong Liu, Xiaohan Wang, Xiaojian Qu, Xiaokang Chen, Xiaokang Zhang, Xiaotao Nie, Xiaoyao Zou, Xiaoyuan Li, Xicheng Guo, Xieting Chu, Xin Cheng, Xin Liu, Xin Xie, Xinbo Xu, Xingchao Liu, Xingchen Liu, Xingkai Yu, Xingyou Li, Xintong Yao, Xinyang Chen, Xinyong Jiang, Xinyu Yang, Xu Chen, Xuanyu Wang, Xubei Zhong, Xuecheng Su, Xuejie Liu, Xuheng Lin, Xujie Fan, Xuncheng Zhao, Xuwei Fu, Y. C. Yan, Y. H. Jiang, Y. T. Wu, Y. W. M., Y. Z. Wang, Yafei Gao, Yang Yang, Yang Zhang, Yanru Ma, Yanwen Huang, Yao Li, Yao Meng, Yao Zhao, Yaofeng Sun, Yaohui Wang, Yaoyang Ye, Yehang Yin, Yexinrui Wu, Yi Qian, Yi Tao, Yi Yu, Yichao Zhang, Yichen Jiang, Yicheng Wang, Yifan Ding, Yifan Shi, Yifeng Peng, Yifeng Zhai, Yijia Wu, Yiliang Xiong, Yilun Wang, Ying He, Ying Zhou, Yingjia Luo, Yinmin Zhong, Yiping Wang, Yisong Wang, Yixiang Zhang, Yixiao Chen, Yixuan Tan, Yixuan Wei, Yiyang Ma, Yiyao Yang, Yiyuan Liu, Yizai Cai, Yizhen Wei, Yizhi Wang, Yonglun Yang, Yongqi Zhuo, Yongqiang Guo, Yongtong Wu, Yu Wu, Yu Zhang, Yuan Bian, Yuan Cheng, Yuan Ou, Yuan Sun, Yuanfan Xu, Yuanhang Sun, Yuanhao Li, Yuchen Liu, Yuchen Yao, Yudong Han, Yuduan Wang, Yuhan Wu, Yuhao Meng, Yuheng Zou, YuKun Li, Yunchuan Wang, Yunfan Xiao, Yunfan Xiong, Yupeng Chen, Yuqian Cao, Yuqian Wang, Yuqing Chen, Yushun Zhang, Yutong Lin, Yuwei Xiao, Yuxian Gu, Yuxiang Chen, Yuxiang Huang, Yuxiang Luo, Yuxiang You, Yuxin Chen, Yuxin Xiang, Yuxuan Liu, Yuxuan Zhou, Yuyang Zhou, Yuzhe Guo, Yuzhen Huang, Yuzhuo Bai, Z. Y. Z., Zanlin Ni, Zehao Wang, Zehua Zhao, Zehui Ren, Zejun Zhao, Zhangli Sha, Zhanying Wang, Zhaochen Zhang, Zhaoshuai Du, Zhe Fu, Zhean Xu, Zhenda Xie, Zheng Liu, Zhengyan Zhang, Zhenhua Dong, Zhewen Hao, Zhibang Wang, Zhibin Gou, Zhicheng Ma, Zhihao Li, Zhihong Shao, Zhihuan Huang, Zhijie Li, Zhirui Lu, Zhixian Huang, Zhixuan Chen, Zhixuan Pan, Zhiyu Wu, Zhizhou Ren, Zhu He, Zhuoshu Li, Zhuping Zhang, Zian Xu, Zihao Wang, Zihui Gu, Zijia Zhu, Zili Zhang, Zilin Li, Zilong Hou, Zilong Lyu, Ziqiao Wang, Ziwei Xie, Ziya Zhang, Ziyi Gao, Zizheng Pan, Zonglin Li, Zongqing Yao, Zui Chen, Zuofan Wu, Chenchen Ling, Chengyu Hou, Chong Chen, D. Li, Di Qi, Dongjie Ji, Fang Wei, Fanyi Xia, Fei Xie, Feiyi Tan, Hailong Guo, Haiyan Zhai, Hui Zhou, Huihui Tan, Huijie Li, Jia Luo, Jia Song, Jialu Cai, Jian Liang, Jiangting Zhou, Jiaqi Gao, Jiayi Shao, Jie Chen, Jieyu Yang, Jin Chen, Jingde Zhang, Jingzi Zhou, Jinqian Wang, Jinyang Liu, JinZhao Sun, Junhua Ling, Junmin Zheng, Kaicheng Yang, Le Su, Leyi Xia, Liangfeng Ding, Lin Zhuo, Linwang Ma, Linyan Zhu, Liyu Cai, Luqi Yao, M. K. Zhang, Meng Li, Miao Lin, Miaojun Wang, Min Zhang, Mingming Li, Mingming Wang, Mingze Yin, Minmin Han, Nan Cao, Ningxin Ma, Panpan Wang, Peihan Lin, Peng Sun, Peng Zhang, Qian Ying, Qiang Xiang, Qiao Wang, Qingmiao Mao, Qiwei Jiang, Rongli Jin, Ruyi Chen, Sha Tao, Shangmian Sun, Shaoqing Wu, Shichao Zou, Si Lei, Tianyang Zhang, Tianyu Sun, Tingting Yin, W. L. Xiao, Wei An, Wei Li, Wei Wang, Weiwei Lin, Wenqing Hou, X. Lin, Xiangfei Meng, Xianzhu Huang, Xiao Peng, Xiaoqian Li, Xiaoting Zhang, Xiaowen Sun, Xiaoxiang Wang, Xiaoyu Ye, Xinrou Zhang, Xinyu Zhang, Xue Cao, Xueyin Chen, Yanan Zhou, Yanhong Xu, Yao Xia, Yao Xu, Yi Shao, Yihong Zhang, Yiling Ma, Ying Tang, Yining Lou, Yiru Chen, Yishi Piao, Yixuan Chen, Yong Xiong, Yuchen Xuan, Yuehan Yang, Yuer Xu, Yukun Zha, Yunxian Ma, Yuping Lin, Yuting Yan, Yutong Xie, Yuwen Sheng, Yuxuan Zhu, Zekai Zhang, Zhe Ju, Zhenzhen Lin, Zheren Gao, Zheyang Sun, Zhigang Yan, Zhongyu Wu, Zi Wang, Zihua Qu, Ziling Yan, Ziyi Wan

### [Score Centering Stabilizes Off-policy Reinforcement Learning](https://arxiv.org/abs/2609.20807)
09/17/26 -- Martin Marek, Max Ryabinin

### [Nature Is Our Learning Environment](https://periodic.com/news/nature-is-our-learning-environment)
09/15/26 -- Periodic

### [AI Infrastructure at Periodic](https://periodic.com/news/ai-infrastructure-at-periodic)
09/15/26 -- Periodic

### [MiMo v2.6 RL Run](https://mimo.xiaomi.com/rl/)
09/15/26 -- Xiaomi MiMo

### [Forty Shades of Blue: Quality-Diversity Alignment via Mode-Conditioned Reinforcement Learning](https://arxiv.org/abs/2609.14896)
09/14/26 -- Jiayi Yuan, Hangoo Kang, James Jihao Liu, Yejin Choi, Vikram Iyer, Liwei Jiang, Natasha Jaques

Another RL method to solve the [artificial hivemind](https://arxiv.org/abs/2510.22954) problem. Adds “mode” tokens. Each “mode token” is trained to produce outputs distinct from the other mode tokens. Trained with a dual quality-diversity reward.

### [OM-1: Frontier Robot Intelligence, Learned Firsthand from Humans](https://www.rewardai.com/blog/OM-1/)
09/14/26 -- Reward AI

Some Fei Fei Li students trained a robot based on a bunch of data of people with a camera strapped on their head. Results are pretty impressive.

### [LLMs as Oracles: Reliance on LLMs for Subjective Personal Questions](https://arxiv.org/abs/2609.14849)
09/13/26 -- Myra Cheng, Lujain Ibrahim, Grace Liu, Michelle S. Lam, Vishakh Padmakumar, Nick Madibekov, Diyi Yang, Dan Jurafsky

HCI study of how humans use LLMs as “all-knowing authorities on subjective personal questions” for “offloading judgement and decision-making to AI”. Studies WildChat/ThoughtTrace data from 2023-2026 and <u>builds a privacy-preserving data donation tool to analyze individuals’ longitudinal usage data (woooah!!).</u>

### [Hacking OpenAI](https://www.hacktron.ai/blog/hacking-openai?utm_source=x&utm_medium=social-founder&utm_campaign=disclosure&utm_content=openai-launch)
09/13/26 -- Harsh Jaiswal, Mohan Pedhapati, Rahul Maini

### [We Must Pace the Frontier](https://darioamodei.com/post/we-must-pace-the-frontier)
09/12/26 -- Dario Amodei

### [A Severe Misalignment of AI in Mathematics](https://mathandai.org/)
09/11/26 -- Math and AI

### [Learning to Solve Hard Problems in RL for LLMs by Never Giving Up](https://arxiv.org/abs/2609.13443)
09/11/26 -- Michael Noukhovitch, Hamish Ivison, Nathan Lambert, Aaron Courville

RL method to keep generating rollouts until a model is correct. If you get the async RL training correct, this outperforms GRPO, especially on hard problems

### [How Good Are Frontier Models at Physics? Expert Re-Grading Reveals Broken Evaluations and Near-Saturation of Leading Benchmarks](https://arxiv.org/abs/2609.13009)
09/11/26 -- Ali Ansari, Haoran Sun, Andy Zeyi Liu, Mark Jabbour, Yongshan Ding, Steven Girvin, Yu He, Sohrab Ismail-Beigi, Aleksander Kubica, Owen D. Miller, Corey O'Hern, Vidvuds Ozolins, David Poland, A. Douglas Stone, Frank C. van den Bosch, Logan Wright, Navid Akbari, Santanu Antu, Kangle Cai, Andrew Calabrese-Day, Mateo Cárdenes Wuttig, Meng Cheng, Barry T. Chiang, Ali Ghorashi, Shouzhen Gu, Haoyang Huang, Zhibo Kang, Lukas Kienesberger, Hantian Liu, Charles Lomba, Zhongling Lu, Wenchao Ma, Rohin E. McIntosh, Evan McKinney, Ivan Rojkov, Xulei Sun, Yarone Meir Tokayer, Naveen Balaji Umasankar, Mira Varma, Leda Wang, Qimin Wang, Tyler Wang, Haoyu Wei, Jinming Yang, Jinchen Zhao, Sherlock Tingrui Zhao, Qinyuan Zheng, Jay S. Zou, Lucas Baker, Arman Cohan, John Sous

Many frontier benchmarks are actually saturated (On Fable 5, HLE Physics goes from 47 → 75; CriPt goes from 28 → 78; CMT goes from 53 → 85). Agrees with a [blog from FutureHouse](https://www.futurehouse.org/research/hle-exam) last summer (”About 30% of HLE chemistry/biology answers are likely wrong”). After fixing physics benchmarks, Fable 5/GPT 5.6 Sol performs at ~80% on the *most difficult* benchmark (HLE Physics), implying that we are actually much closer to saturating all current (Physics QA) benchmarks than we thought.

### [AI researchers debate how close we are to recursive self-improvement · Beren Millidge, John Schulman, and Charlie O’Neill](https://www.youtube.com/watch?v=PrSf7IOYu-I)
09/11/26 -- Dwarkesh Patel

### [Curating 25 Trillion Tokens for LLM Pre-Training](https://openathena.ai/blog/marin-data-pipeline-overview/)
09/11/26 -- Will Held

### [Persimmon](https://persimmon.humansand.ai/blog/persimmon.html)
09/10/26 -- humans&

### [deepseek-ai/deepseek-recipe](https://github.com/deepseek-ai/deepseek-recipe)
09/10/26 -- DeepSeek-AI

### [Economic Scenarios for Transformative AI](https://www.anthropic.com/institute/econ-scenarios)
09/09/26 -- Anthropic Economics

anthropic econ paper

### [COMS 4705: Natural Language Processing](https://www.cs.columbia.edu/~johnhew/coms4705/index.html)
09/09/26 -- John Hewitt

### [On the Navier–Stokes Millennium Prize Problem](https://openai.com/index/navier-stokes-solution/)
09/08/26 -- OpenAI

(OpenAI)

### [Pretraining progress is mostly coming from data](https://www.dwarkesh.com/p/pretraining-progress-is-mostly-data)
09/08/26 -- Dwarkesh Patel, Jerry Han

### [Research acceleration: The view inside OpenAI](https://openai.com/index/research-acceleration-view-inside-openai/)
09/06/26 -- OpenAI

### [τ^τ-Bench: An Environment for End-To-End, Realistic Agent Construction](https://arxiv.org/abs/2609.04611)
09/04/26 -- Quan Shi, Keshav Dhandhania, Karthik Narasimhan, Victor Barres

$\tau^\tau$-bench: a task where an agent has to make another agent which can solve a customer-service chat task. Claude gets 24% while the humans get 82%. 53 total tasks. They discuss failure modes.

### [Formalizing Fermat's Last Theorem](https://www.anthropic.com/research/formalizing-fermats-last-theorem)
09/04/26 -- Anthropic

### [Training frontier knowledge work agents: A 397B RL training guide with SkyRL](https://www.mercor.com/blog/training-frontier-knowledge-work-agents-a-397b-rl-training-guide-with-skyrl/)
09/01/26 -- Charlie Ruan, Sumanth Hegde, Eric Tang, Tyler Griggs, Jungyeon Park, Maanas Baraya, Philipp Moritz, Michael Haines, Edward J. Hu

RL on “1,928 expert-created tasks in management consulting, investment banking, and corporate law” using Harbor format tasks.

16% → 28% pass@1 on “APEX-Agents benchmark” (held-out accuracy) with a Qwen A17B after ~270 steps. 51% → 55% pass@1 on Terminal-Bench 2.1.

Code is released, helpful to have these details.

### [Knowledge Distillation During Mid-Training Favors Reasoning over Factual Recall](https://arxiv.org/abs/2609.01532)
09/01/26 -- Jacqueline He, Howard Yen, Shuyue Stella Li, Margaret Li, Hanqing Zeng, Yinglong Xia, Benyu Zhang, Zhuokai Zhao, Qiang Zhang, Pang Wei Koh, Luke Zettlemoyer, Wen-tau Yih

Using logit distillation in midtraining improves reasoning tasks (MATH, GSM, BBH) way more than knowledge tasks (NaturalQs, TriviaQA). In fact, you can interpolate between next-token prediction and distillation and see the tradeoff. They propose *switch distillation* which “distills on tokens where the teacher is confident” and otherwise falls-back on cross-entropy. SwitchDist gives Pareto-optimal performance after post-training.

### [Distinguishing Forms from Estimators in Interp](https://www.cs.columbia.edu/~johnhew/forms-from-estimators.html)
09/26 -- John Hewitt

Wonderfully written blog post about the SGD-style interp approach that uses preference pairs (applied in the previously linked post).

Starts with a critique of *difference of means*. This is a simple way to find a steering vector, but not very principled. And works through different estimators to finally arrive at DPO-style vectors. Difference of means is a *mean*. It averages all the tokens in the accepted/rejected response pair.

## August

### [On the Design of Qwen3.8-Next Architecture: Evaluation, Efficiency, and Training Stability](https://arxiv.org/abs/2608.30320)
08/31/26 -- Zihan Qiu, Zekun Wang, Xiao Li, Yanpeng Li, Yang Xu, Yixuan Wang, Huaqing Zhang, Rui Men, Bochao Mao, Chengruidong Zhang, Fan Zhou, Hao Luo, Haofeng Huang, Haoran Lian, Haoyan Huang, Hongqing Chen, Jianwei Zhang, Jing Xu, Junjie Wang, Langshi Chen, Liangyu Wang, Linlang Jiang, Man Yuan, Minmin Sun, Peng Jin, Siqi Zhang, Siyu Wang, Xingzhang Ren, Yakai Wang, Yi Zhang, Yiming Dong, Yizhong Cao, Yubo Ma, Yunfei Mao, Bo Zheng, Dayiheng Liu

### [When Do Larger Batches Help Scale LLM Reinforcement Learning?](https://arxiv.org/abs/2608.29296)
08/29/26 -- Ziniu Li, Jinbo Wang, Guanhua Huang, Feiyuan Zhang, Pengbo Li, Alex Chen

### [Terminal-Bench 4.0](https://www.tbench.ai/news/terminal-bench-4-0)
08/28/26 -- Ryan Marten

### [Terminal-Bench-Science 0.1](https://www.tbench.ai/news/terminal-bench-science-0-1)
08/27/26 -- Steven Dillmann

### [Prefix sliding for efficient test-time scaling](https://openreview.net/forum?id=l5BRLIFY3o)
08/26/26 -- Niklas Muennighoff, Zhengyang Wang, Zeyi Chen, Weijia Shi, Binyuan Hui, John Yang, Dapeng Jiang, Mika Senghaas, Fares Obeid, Johannes Hagemann, Sami Jaghouar, Ludwig Schmidt, Percy Liang, Jason Wei, Andrew Y. Ng, Luke Zettlemoyer, Yejin Choi, Mike Lewis

### [The Hugging Face incident and the road ahead](https://openai.com/index/hugging-face-incident-and-the-road-ahead/)
08/26/26 -- OpenAI

### [Effective Learning Rate Governs Loss Dynamics in Language Model Pretraining](https://arxiv.org/abs/2608.24814)
08/25/26 -- Zihan Liu, Ruiheng Zheng, Shaobo Zhang, Changxin Tian, Kunlong Chen, Zhiqiang Zhang, Lei Wu

From [Rosinality](<https://x.com/rosinality/status/2092508377985257631>): Effective learning rate, the ratio of learning rate and weight norm, governs training dynamics. This could allow transferring the settings across norm control methods (by matching effective learning rate).

### [Fast drilldown dashboards from a single Parquet file](https://www.hamiltonulmer.com/customer-dashboards-r2-hyparquet/)
08/21/26 -- Hamilton Ulmer

### [SPADE: Self-Play in Adaptive Synthetic Executable Environments](https://arxiv.org/abs/2608.19197)
08/19/26 -- Bo Liu, Simon Yu, Yiding Jiang, Ao Qu, Andrew Zhao, Zichen Liu, Junsu Kim, Zijian Zhou, Seungone Kim, Tongzheng Ren, Mickel Liu, Hanfei Yu, Zhaorun Chen, Weiyan Shi, Paul Pu Liang, Luke Zettlemoyer, Yejin Choi, Natasha Jaques

From [Rosinality](<https://x.com/rosinality/status/2090354168108048674>): Synthetic environment generation through solver agent and environment generator dynamics. The rewards for environment generator are calculated using the difference of solver rewards conditioned on privileged information or not.

### [Git at any scale](https://cursor.com/blog/git-at-any-scale)
08/18/26 -- Vicent Martí

### [Random samples](https://heiner.ai/blog/2026/08/18/random-samples.html)
08/18/26 -- Heinrich Küttler

This is the same guy that owns the domain [how.rl.works](https://how.rl.works) and [silently changed it](https://github.com/heiner/rl.works/commit/e9c4bd05912ad33ada340116e344c47e55652c45) in 2025.

This (and the rest of his blog) is not about LLMs, but is a refreshing break from the usual programming.

### [Human-AI Collaboration at Scale: Task Criticality, Agency, and Friction across 250,000 Conversations](https://arxiv.org/abs/2611.09902)
08/17/26 -- Yijia Shao, Dora Zhao, Vishakh Padmakumar, Jennifer Wang, Diyi Yang

### [Two API Calls Exposed AI's Hidden Reasoning](https://www.youtube.com/watch?v=P1v1-2CCKD0)
08/17/26 -- Jia-Bin Huang

### [Scaling Domain Data Repetition in LLM Pretraining](https://arxiv.org/abs/2608.14071)
08/14/26 -- Jingwei Li, Xinran Gu, Rui Dai, Xintong Hao, Chengyin Xu, Yan Wu, Shuran Zheng, Jingzhao Zhang

You should have <u>different data repetition rates for different domains!</u> Domains with lower loss can benefit from more repetitions.

### [Rubric Dropout: A Simple Way to Mitigate Reward Hacking in Rubric-Based RL](https://arxiv.org/abs/2608.11669)
08/12/26 -- Minglai Yang, Xinyu Guo, Zhengliang Shi, Utkarsh Tyagi, Mian Zhang, Razvan Dumitru, Sunjie Hou, Yunzhong He, Daniel Yue Zhang, Dan Roth, Ying Liu

From [Rosinality](<https://x.com/rosinality/status/2087830638913056770>): Randomly drop rubric items to suppress reward hacking.

### [Small-Scale Experiments: Are We There Yet?](https://arxiv.org/abs/2608.11859)
08/12/26 -- Nicholas Lourie, Kyunghyun Cho, Karen Ullrich, Sanae Lotfi

From [Rosinality](<https://x.com/rosinality/status/2087795422664204519>): Why is it hard to estimate scaling laws using small scale experiments? Because it is hard to tune hyperparameters for small scale runs. And even with tuned runs there is a practical bound for extrapolation.

### [Cracks in the Foundation: Seemingly Minor Architectural Choices Impact Long Context Extension](https://allenai.org/papers/olmpool)
08/10/26 -- Amanda Bertsch, Luca Soldaini, Matthew R. Gormley, Graham Neubig, Hannaneh Hajishirzi, Kyle Lo, Dirk Groeneveld

Amanda Bertsch had a *ton* of valuable long-context findings from Ai2. It's one area where there's good architecture work to be done!

### [Stealing Reasoning Traces from Proprietary LLM APIs](https://arxiv.org/abs/2608.09867)
08/10/26 -- Alexander Panfilov, David Schmotz, Ilia Shumailov, Luca Beurer-Kellner, Joachim Schaeffer, Ameya Prabhu, Jonas Geiping, Maksym Andriushchenko

### [When Help is Unhelpful: Evaluating AI Tutors for Productive Struggle](https://tutormoments.allen.ai/static/paper/tutormoments-preview.pdf)
08/07/26 -- Albert Zhang, Alexis Ross, Kajal Patel, Julian Bernado, Rebecca Bowie, Ana Trindade Ribeiro, Daniel Halper, Haripriya Valayaputtur, Jacob Andreas, Susanna Loeb, Li Lucy, Kyle Lo, Ryan Knight

462 AI-human tutoring transcripts with 1.5K teacher-annotated “key moments”

### [Towards Physics of Multimodal Pretraining: Knowledge Flow, Modality Synergy, Early Unification, and Recipes](https://arxiv.org/abs/2608.05000)
08/05/26 -- Junlin Han, Shengbang Tong, David Fan, Minghao Chen, Philip Torr, Filippos Kokkinos, Mike Lewis

An empirical study of vision-language pretraining. Findings:
1. **knowledge flow** - how language, vision QA and vision generation transfer knowledge
2. **synergy vs. competition** - data complexity drives “synergy” between modalities. some architecture choices promote synergy over others (shared attention, modality-specific FFNs)
3. **early unification** - joint multimodal pretraining is better than text-only pretraining, then multimodal adaptation
4. **scaling** - showed small-to-large scale experiments up to 13.5B MoE on 2T toks

Experiments:

- Experiment 1 - language helps vision QA and vision generation. vision QA helps vision generation but hurts language. vision generation helps nothing.
- Experiment 2 - Lower complexity tasks transfer better. Architecture decisions (shared attention, norms) can reduce competition for model capacity.
- Experiment 3 - Keep vision/text data split 50/50 SSTK/DCLM. Then, make a bunch of transformer architecture changes. The most important change was decoupling FFNs. (note: people already did this)
- Experiment 4 - Bringing it all together — if you decouple the FFN + train only on “simple” data (solid colors for vision, repeated strings for language), then you get cross-modal transfer in all 4 modeling setups! 
- Experiment 5 - When to start unified vision-language pretraining?

Low-complexity data finding was crazy. I don’t think this is “good news” for vision transfer. It also felt like there was a confounder that the authors did not bother to explore. Improvement using from-scratch multimodal pretraining vs. late-fusion was low (+1.1% on core-11 language benchmarks, +1% on VQA benchmarks). The optimal modality mix ratio (70/25/5% text/vqa/vgen) and that shared attention + modality-specific FFNs (MoE) is good to know.

### [Mixture-of-Kittens: our open-source MoE megakernel for NVL72s](https://cursor.com/blog/mixture-of-kittens)
08/04/26 -- Stuart Sul, Nash Brown, Henry Wildermuth, William Lin, Federico Cassano

Megakernel for forwards/backwards MoEs. 2x throughput for inference, 1.25x throughput for backwards. Improvements based on:

1. “pulling” tokens to GPUs hosting experts instead of “pushing” tokens. this better saturates NVL72 bandwidth by using both communication directions;
2. fused it all into one [3K line megakernel](https://github.com/cursor/mixture-of-kittens/blob/main/csrc/mok_megakernel.cuh) (you can do this because NVLink);
3. ring token buffers (the GPU has arriving tokens land in moderately-sized buffers. it computes each buffer in order, so the CPU always knows where to put arriving tokens). This frees up CPU use b/c it’s no longer looking for free space;
4. the partition the GPUs so X number of SMs are *always* doing computation and Y number of SMs are *always* doing communication (rather than the scheduler deciding). Using ~1/3 of SMs for communication will saturate NVLink

**Opinion:** We’re no longer in the regime of “[simple](https://hazyresearch.stanford.edu/blog/2025-09-28-tp-llama-main) [stuff](https://hazyresearch.stanford.edu/blog/2025-05-27-no-bubbles) [works](https://arxiv.org/abs/2407.08608) with 2x improvement”. This is the same, if not less, of a throughput multiplier for a *far greater amount of work*. They also didn’t estimate how much each individual improvement worked, and if I had to guess there was 1-2 things here that are responsible for most of the improvement

### [LongCat Sparse Attention: Taming the Lightning via Streaming-aware Hierarchical Cross-Layer Indexing](https://arxiv.org/abs/2608.01662)
08/03/26 -- Wen Zan, Jiaqi Zhang, Jianchao Tan, Hong Liu, Cunguang Wang, Xiang Li, Duyue Ma, Guanyu Wu, Yifan Lu, Fengcun Li, Yerui Sun, Peng Pei, Yuchen Xie, Xunliang Cai

From [Rosinality](<https://x.com/rosinality/status/2084546415263350805>): LongCat Sparse Attention. Based on DSA it incorporates SWA and attention sinks, indexer reuse across layers, and blockwise filtering before final indexing.

### [Qwen-CUA: Native Computer Use for (almost) Everything](https://arxiv.org/abs/2608.02352)
08/03/26 -- Dunjie Lu, Shuai Bai, Tianyi Bai, Sicheng Fan, Chang Gao, Jian Guan, Feng Hu, Mianqiu Huang, Xingyang Huang, Yizhen Jiang, Yuheng Jing, Dehui Kong, Ning Li, Dayiheng Liu, Shixuan Liu, Zheng Liu, Que Shen, Bowen Wang, Junli Wang, Chencan Wu, Rui Xie, Tianbao Xie, Zhihui Xie, Haiyang Xu, An Yang, Tao Yu, Wenzhen Yuan, Xi Zhang, Zhenru Zhang, Mingkang Zhu, Zhaoqing Zhu, Yizhong Cao, Kai Dang, Binyuan Hui, Kaixin Li, Junyang Lin, Haiquan Wang, Zekun Wang, Yiheng Xu, Fan Yan, Mengqi Yuan, Danyang Zhang, Jiajun Zhang, Zhipeng Zhang, Fan Zhou, Fan Zhou

From [Rosinality](<https://x.com/rosinality/status/2084567675775209864>): Computer use training from Qwen. It is an important capability now, and I think it opens interesting aspects like multimodality including video and human trajectory collection (which is notorious).

### [Training nGPT](https://arxiv.org/abs/2608.01284)
08/02/26 -- Ilya Loshchilov, Boris Ginsburg

From [Rosinality](<https://x.com/rosinality/status/2084535924986167520>): nGPT training recipe. Turns out that it requires many tricks (and some people keep trying it).

## July

### [Introducing Inkling-Small](https://thinkingmachines.ai/news/inkling-small/)
07/30/26 -- Thinking Machines Lab

### [Can AI agents conduct open-ended AI research? Early evidence from two case studies](https://arxiv.org/abs/2607.27191)
07/29/26 -- Peter Kirgis, Sayash Kapoor, Andrew Schwartz, Stephan Rabanser, David Africa, Konstantinos Voudouris, Viet Nguyen, Toby Pilditch, Magda Dubois, Harry Coppock, Cozmin Ududec, Nitya Nadgir, Matilda Orona, Tilman Bayer, Derrick Chan-Sew, Yue Ling, Abhishek Shetty, Helen Toner, Gillian Hadfield, Seth Lazar, Steve Newman, Shoshannah Tekofsky, Rishi Bommasani, Arvind Narayanan

### [A dataset of rated conceptual arguments](https://arxiv.org/abs/2607.27499)
07/29/26 -- Emery Cooper, Caspar Oesterheld, Linh Chi Nguyen, Alexander Kastner, Ethan Perez

### [Pangram 4 Technical Report](https://arxiv.org/abs/2607.27183)
07/29/26 -- Ben Glickenhaus, Katherine Thai, Jenna Russell, Elyas Masrour, Yue Han, Max Spero, Bradley Emi

### [How enabling two settings tripled our scores on the ARC-AGI-3 benchmark](https://openai.com/index/how-two-settings-tripled-our-arc-agi-3-scores/)
07/29/26 -- OpenAI

### [Kimi K3: Open Frontier Intelligence](https://arxiv.org/abs/2607.24653)
07/27/26 -- Kimi Team, Tongtong Bai, Yifan Bai, Yiping Bao, M. C., Jianfeng Cai, Xinyuan Cai, Peizhou Cao, Yuxuan Cao, Ziwei Chai, Y. Charles, H. S. Che, Guanduo Chen, Guangyu Chen, Guanzheng Chen, Huarong Chen, Jia Chen, Jianlong Chen, Jun Chen, Kexin Chen, Peng Chen, Ruijue Chen, Wentao Chen, Xin Chen, Yang Chen, Yanru Chen, Yifei Chen, Yingjiang Chen, Yuankun Chen, Yujie Chen, Yutian Chen, Zhirong Chen, Dazhi Cheng, Yean Cheng, Jialei Cui, Jingbing Cui, Anqi Dai, Jiaqi Deng, Hao Ding, Rui Ding, Shaofeng Ding, Mengfan Dong, Mengnan Dong, Yuhao Dong, Yuxin Dong, Angang Du, Chenzhuang Du, Dikang Du, Jusen Du, Yulun Du, Yu Fan, Jing Feng, Qiulin Feng, Yichen Feng, Kelin Fu, Qiang Fu, Fuxuan Gao, Hongcheng Gao, Jingyue Gao, Tong Gao, Weijia Gao, Shangyi Geng, Jie Gong, Linhu Gong, Shengao Gong, Xiaochen Gong, Qizheng Gu, Yicheng Gu, Shuhao Guan, Haiqing Guo, Shiqi Guo, Xiang Guo, Zhengyan Guo, Beixi Hao, Wenxin Hao, Xiaoru Hao, Dailan He, Haotian He, Lehan He, Qi He, Weiran He, Xinran He, Xinyi He, Yibo He, Yunjia He, Chao Hong, Tiange Hong, Hao Hu, Jiaxi Hu, Ruikun Hu, Weiming Hu, Yangyang Hu, Zhenxing Hu, Liang Hua, Jinbin Huang, Ke Huang, Ruiyuan Huang, Siying Huang, Weixiao Huang, Yan Huang, Zhengjie Huang, Zhiqi Huang, Yulong Hui, Chaobo Jia, Yutong Jiang, Zhejun Jiang, Zuoyou Jiang, Wenyi Jin, Xinyi Jin, Yu Jing, Huanjun Kong, Guokun Lai, Aidi Li, Cheng Li, Chengyuan Li, Cong Li, Fang Li, Guanyu Li, Haoyang Li, Jia Li, Junxiong Li, Lei Li, Letian Li, Lincan Li, Weihong Li, Wentao Li, Xintong Li, Yang Li, Yishen Li, Yiwei Li, Yuxiao Li, Zhaowei Li, Zhaoxi Li, Zheming Li, Zhengxiao Li, Zhiyuan Li, Jiawei Lin, Xiaohan Lin, Yibo Lin, Zichao Lin, Ziyan Lin, Bill Liu, Boxiao Liu, Chuan Liu, Liang Liu, Shaowei Liu, Shudong Liu, Shuran Liu, Tianwei Liu, Weizhou Liu, Yangyang Liu, Yanming Liu, Yibo Liu, Yipeng Liu, Zhengying Liu, Zhiheng Liu, Enzhe Lu, Haoyu Lu, Linqiang Lu, Tingzhan Lu, Zhiyuan Lu, Aotian Luo, G. Luo, Junyu Luo, Yifan Luo, B. Lyu, Wenzhou Lyu, Shaoguang Mao, Yuan Mei, Xin Men, Minqing Ni, Yixuan Niu, Siyuan Pan, Shujun Peng, Zhangyang Qi, Ruoyu Qin, ZeChao Qin, Zeyu Qin, Haiquan Qiu, Jianxin Qiu, Jiezhong Qiu, Bowen Qu, Yuhao Qu, Zeyu Shang, Youbo Shao, Han Shen, Jincheng Shi, Juanfeng Shi, Lidong Shi, Shengyuan Shi, Wingchun Siu, Pengwei Song, Xiaoxi Song, Jianlin Su, Yunfeng Su, Zhaochen Su, Lin Sui, Jingsong Sun, Junyao Sun, Shaoning Sun, Shuzhe Sun, Tongyu Sun, Yujun Sun, Yunpeng Tai, Chuning Tang, Heyi Tang, Sirui Tang, Zecheng Tang, Chaoran Tian, Rongpeng Tian, Yu Tian, Wei Tu, Chensi Wang, Chuang Wang, Chunjie Wang, Dinglu Wang, Feng Wang, Hailong Wang, Haiming Wang, Hao Wang, Huaqing Wang, Hui Wang, Jiayi Wang, Jinglong Wang, Jinhong Wang, Jiuzheng Wang, Linian Wang, Shaobo Wang, Shenzhi Wang, Shuyi Wang, Si Wang, Siyuan Wang, Tianfu Wang, Wenjue Wang, Xingran Wang, Xinmei Wang, Xinyuan Wang, Xusheng Wang, Yalin Wang, Yangkun Wang, Yao Wang, Yaoyu Wang, Yejie Wang, Yiqin Wang, Yucheng Wang, Yuzhi Wang, Zhaoji Wang, Zhaowei Wang, Zhengtao Wang, Zhenhao Wang, Zhongsheng Wang, Zifan Wang, Chu Wei, Ming Wei, Shouxin Wei, Zichen Wen, Fan Wu, Haoning Wu, Rucong Wu, Wenhao Wu, Xiaoxue Wu, Yingcong Wu, Yongqi Wu, Yuxin Wu, Zijian Wu, Xinglang Xian, Chenxuan Xiang, Yuye Xiang, Bocheng Xiao, Chenjun Xiao, Xin Xiao, Jin Xie, Xiaotong Xie, Yifeng Xie, Zhe Xie, Bowei Xing, Yiming Xiong, Baosheng Xu, Boyu Xu, Jiale Xu, Jianfan Xu, Jing Xu, Jinjing Xu, L. H. Xu, Qingtao Xu, Shuyao Xu, Suting Xu, Tiantian Xu, Tianxiang Xu, Weixin Xu, Xinran Xu, Yangchuan Xu, Ye Xu, Yueni Xu, Ziyao Xu, Haonan Xue, Junjie Yan, Yaoyao Yan, Fan Yang, Guangyao Yang, Hao Yang, Junwei Yang, Ruoyu Yang, Wenjie Yang, Xiaofei Yang, Xinyu Yang, Yi Yang, Yiling Yang, Ying Yang, Yuchen Yang, Zhen Yang, Zhilin Yang, Zian Yang, Zuhao Yang, Haotian Yao, Dan Ye, Haoran Ye, Wenjie Ye, Zhanbo Ye, Bohong Yin, Haoxiang Yin, Xietong Yin, Chengzhen Yu, Haozhen Yu, Longhui Yu, Shengnan Yu, Shuying Yu, Tianxiang Yu, Enming Yuan, Mengjie Yuan, Tongtian Yue, Wei Yue, Yang Yue, Dunyuan Zha, Haobing Zhan, B. H. Zhang, Dehao Zhang, Fei Zhang, Hao Zhang, Haoyuan Zhang, Huanyu Zhang, Jiapei Zhang, Jiaxuan Zhang, Jin Zhang, Kaiyi Zhang, Miaozhen Zhang, Puqi Zhang, Qinglei Zhang, Rong Zhang, Rui Zhang, Shaoshuai Zhang, Shiyi Zhang, Xiaobin Zhang, Xiaoyun Zhang, Y. Zhang, Yangkun Zhang, Ye Zhang, Yichi Zhang, Yikun Zhang, Yizhi Zhang, Yongting Zhang, Yu Zhang, Yutao Zhang, Yutong Zhang, Zheng Zhang, Zijing Zhang, Bin Zhao, Chenguang Zhao, Feifan Zhao, Jinglun Zhao, Jinxiang Zhao, Shuai Zhao, Wenshuo Zhao, Xiangyu Zhao, Xuanle Zhao, Yikai Zhao, Zijia Zhao, Haozhi Zheng, Huabin Zheng, Ruihan Zheng, Shaojie Zheng, Tengyang Zheng, Haofeng Zhong, Lei Zhong, Longguang Zhong, M. Zhou, Qiankang Zhou, Runjie Zhou, Ruozhang Zhou, Xinyu Zhou, Yiqiao Zhou, Zaida Zhou, Jinguo Zhu, Liya Zhu, Xinhao Zhu, Yangjunfeng Zhu, Yuxuan Zhu, Zhen Zhu, Chen Zhuang, Weiyu Zhuang, Xinxing Zu

### [Introducing Claude Opus 5](https://www.anthropic.com/news/claude-opus-5)
07/24/26 -- Anthropic

### [A Defense of the Quadratic Model](https://arxiv.org/abs/2607.21716)
07/23/26 -- Alexandru Meterez, Pranav Ajit Nair, Depen Morwani, Cengiz Pehlevan, Sham Kakade, Alex Damian

### [Open Models Dashboard](https://dashboard.interconnects.ai/?axrange=all&axhide=glm%2Chunyuan%2Cminimax%2Cmimo%2Cgranite%2Cminicpm%2Csmol%2Clfm%2Cbloom%2Copenai_gpt%2Cclaude%2Cgemini#arxiv-mentions)
07/23/26 -- Interconnects

Nathan Lambert (Interconnects) open-weight model statistics. Mostly about how good Qwen and Chinese models are at adoption

### [LLMs Get Lost in Evolving User Intent](https://arxiv.org/abs/2607.20734)
07/22/26 -- Jihoon Tack, Philippe Laban, Jennifer Neville

Another nice paper from Microsoft about with usability measures for LLMs.

### [How much science is verifiable? Results from replicating ICML 2026 oral papers](https://sai.science/blog/how-much-science-is-verifiable)
07/22/26 -- SAI Labs

Cool! Estimated papers cost a median $8.9K and max $2.2M for replication (just the claims in the manuscript). Of 168 orals, 105 were considered “fully replicated” and 34 could reproduce at least 40% of claims. The biggest failure modes were: (1) code doesn’t run; (2) numbers don’t match paper; (3) no data / code / models released. ([full results](https://sai.science/icml)). Created by a company named [sai.science](https://sai.science).

### [Marin: Open Development of Frontier AI](https://www.youtube.com/watch?v=m5pn6XH9rdM)
07/22/26 -- Percy Liang

### [marcelroed/gigatoken](https://github.com/marcelroed/gigatoken)
07/20/26 -- Marcel Rød

100x faster tokenization. Yes, actually.

### [There is no free benchmark: An institutional view of legal AI benchmarking](https://www.pnas.org/doi/10.1073/pnas.2509757122)
07/20/26 -- Neel Guha, Andy K. Zhang, Christine Tsang, Christopher D. Manning, Julian Nyarko, Daniel E. Ho

Benchmarks are now used by *institutions* to make decisions (e.g. models over a particular benchmark score may be subject to federal approval). Since scientists are no longer the sole consumers of benchmarks, we need to scrutinize who and how benchmarks are created. This paper attempts this for legal AI.

### [Understanding Reasoning from Pretraining to Post-Training](https://arxiv.org/abs/2607.16097)
07/17/26 -- Jingyan Shen, Ang Li, Salman Rahman, Yifan Sun, Micah Goldblum, Matus Telgarsky, Pavel Izmailov

Extend pretraining scaling laws to post-RL perf by using pretraining chess puzzles. Then, they examine whether or not RL “sharpens the SFT’s preferred moves” and show that on hard puzzles the RL stage indeed finds new moves not under the support of the SFT policy. They did **not** analyze how pretraining <u>changes</u> interaction with RL performance.

### [Inkling: Our open-weights model](https://thinkingmachines.ai/news/introducing-inkling/)
07/15/26 -- Thinking Machines Lab

975B A41B (and a smaller A12B) trained on 45T tok open-weight multimodal model. Not SOTA, but heavy focus on multimodal (worse than Gemini 3.1 Pro, but that’s a bit hidden). Nice details on: dMel for audio; 40x40 patches with hMLP for images. Details on benchmarks. Uses muP, Muon for “large matrices”, large-scale RL.

### [Extractable Memorization From First Principles](https://arxiv.org/abs/2607.12649)
07/14/26 -- A. Feder Cooper, Marika Swanberg, Jamie Hayes, Lea Duesterwald, Christopher De Sa, Georgios Kaissis, Daniel E. Ho, Mark A. Lemley, Percy Liang

Some empirical experiments on Olmo 2 + wikipedia data. 

Argues that extraction eval needs: (1) a reasonable baseline of data outside the train window (e.g. PPL over wikipedia text from 2024 vs. 2026); (2) calibrate the memorization threshold depending on domain

### [Updates](https://yoavartzi.com/log/updates-20260713.html)
07/13/26 -- Yoav Artzi

A nice examples of an updates blog. It had a note about that grad bottleneck paper I liked. An excerpt:

> MemSinks is an interesting line of work from Aditi Raghunathan’s lab. The [first paper](https://arxiv.org/abs/2507.09937) is almost a year old. The [more recent one](https://arxiv.org/abs/2606.13873) is more mature and is focused on unlearning. The idea is simple: designate a subset of your parameters as “sinks”, and activate only a small subset of these for each training example. To unlearn an example, just turn off the sinks activated for it. I generally like the idea of baking the properties we want from LLMs into training from scratch, in contrast to post-and-pray. I also find the exploration ideas in Dylan Foster’s [recent work](https://arxiv.org/abs/2510.11686) quite interesting. Simple, but effective idea: sample plenty from your model, but only compute rewards to a subset of rollouts that will give you good coverage of the space under some representation. So, you get sample efficiency in terms of reward computations.

### [Domain-Aware Scaling Laws Uncover Data Synergy](https://arxiv.org/abs/2607.11052)
07/13/26 -- Kimia Hamidieh, Lester Mackey, David Alvarez-Melis

From [Rosinality](<https://x.com/rosinality/status/2076988387630743559>): Could a dataset pair have synergy, such that, if used together, it could be more effective than the sum of their effects (on the benchmarks)?

### [GDP.pdf: Benchmarking Grounded Multimodal Reasoning over Professional PDF Documents](https://arxiv.org/abs/2607.11192)
07/13/26 -- Suhaas Garre, Emily Ritchie, Sushant Mehta, Edwin Chen

### [The 4-bitter Lesson](https://humansand.ai/blog/nvfp4-rl)
07/10/26 -- Ziang Li

First open-source NVFP4 recipe for RL training. Shows long-term RL run on Qwen 3 30B A3B on DAPO 17K.

### [Video Generation Models are General-Purpose Vision Learners](https://arxiv.org/abs/2607.09024)
07/10/26 -- Letian Wang, Chuhan Zhang, Rishabh Kabra, Jasper Uijlings, Steven Waslander, Andrew Zisserman, Joao Carreira, Kaiming He, Misha Andriluka, Eduard Gabriel Bazavan, Andrei Zanfir, Cristian Sminchisescu

From [Rosinality](<https://x.com/rosinality/status/2076576380041527435>): Video generative pretraining and multi-task post-training with unified loss (such as RGB prediction).

### [GPT 5.6 report](https://openai.com/index/gpt-5-6/)
07/09/26 -- OpenAI

While there are no technical details, the choice of benchmarks / capability groups are interesting.

### [DSpark: Confidence-Scheduled Speculative Decoding with Semi-Autoregressive Generation](https://arxiv.org/abs/2607.05147)
07/06/26 -- Xin Cheng, Xingkai Yu, Chenze Shao, Jiashi Li, Yunfan Xiong, Yi Qian, Jiaqi Zhu, Shirong Ma, Xiaokang Zhang, Jiasheng Ye, Qinyu Chen, Chengqi Deng, Jiping Yu, Damai Dai, Zhengyan Zhang, Yixuan Wei, Yixuan Tan, Wenkai Yang, Runxin Xu, Yu Wu, Zhean Xu, Xuanyu Wang, Muyang Chen, Rui Tian, Xiao Bi, Zhewen Hao, Shaoyuan Chen, Huanqi Cao, Wentao Zhang, Anyi Xu, Huishuai Zhang, Dongyan Zhao, Wenfeng Liang

### [Is numerical optimization theory irrelevant to machine learning practice in 2026?](https://www.cs.ubc.ca/~schmidtm/Documents/2026_ICML_Tutorial.pdf)
07/06/26 -- Mark Schmidt

### [Trust Region Policy Distillation](https://arxiv.org/abs/2607.04751)
07/06/26 -- Zhengpeng Xie, Li Lyna Zhang, Zeke Xie, Mao Yang

From [Rosinality](<https://x.com/rosinality/status/2074450708837879915>): Using an interpolated target between student and teacher to reduce the gap for OPD.

### [Rethinking On-Policy Self-Distillation for Thinking Models](https://arxiv.org/abs/2607.05184)
07/06/26 -- Simran Kaur, Narutatsu Ri, Yinghui He, Liam Fowl, Sanjeev Arora

From [Rosinality](<https://x.com/rosinality/status/2074461512014405812>): Using privileged information (OPSD) reduces the branching behavior of the reasoning trajectory. If we can make OPSD work reliably then it could be a real breakthrough. But would it be possible?

### [Gemma 4 Technical Report](https://arxiv.org/abs/2607.02770)
07/02/26 -- Gemma Team, Sherif El Abd, Vaibhav Aggarwal, Robin Algayres, Alek Andreev, Olivier Bachem, Ian Ballantyne, Cormac Brick, Victor Cărbune, Michelle Casbon, Mayank Chaturvedi, Aditya Chawla, Victor Cotruta, Alice Coucke, Phil Culliton, Robert Dadashi, Lucas Dixon, Mohamed Elhawaty, Utku Evci, Clément Farabet, Johan Ferret, Filippo Galgani, Sertan Girgin, Jean-Bastien Grill, Maarten Grootendorst, Jiaxian Guo, Cassidy Hardin, Yanzhang He, Steven M. Hernandez, Omri Homburger, Léonard Hussenot, Juyeong Ji, Armand Joulin, Aishwarya Kamath, Parnian Kassraie, Olivier Lacombe, Preethi Lahoti, Gaël Liu, Gus Martins, Luciano Martins, Tatiana Matejovicova, Ramona Merhej, Nikola Momchev, Sneha Mondal, Ryan Mullins, Sindhu Raghuram Panyam, Shreya Pathak, Sarah Perrin, André Susano Pinto, Etienne Pot, Angéline Pouget, Alexandre Ramé, Sabela Ramos, Douglas Reid, David Rim, Morgane Rivière, Karsten Roth, Louis Rouillard, Omar Sanseviero, Pier Giuseppe Sessa, Shane Settle, Danila Sinopalnikov, Sara Smoot, Piotr Stanczyk, Andreas Steiner, Lawrence Stewart, Ilya Tolstikhin, Michael Tschannen, Anton Tsitsulin, Nino Vieillard, Renjie Wu, Pingmei Xu, Haichuan Yang, Edouard Yvinec, Biao Zhang, Li Zhang, Joe Zou, Nicolas Aagnes, Abdelrahman Abdelhamed, Jakub Adamek, Shivani Agrawal, Shubham Agrawal, Ibrahim Alabdulmohsin, Jean Baptiste Alayrac, Uri Alon, Chandramouli Amarnath, Ankesh Anand, Chrysovalantis Anastasiou, Setareh Ariafar, François-Xavier Aubet, Kyriakos Axiotis, Federico Barbero, Joelle Barral, Alexei Bendebury, Urs Bergmann, Stanley Bileschi, Kat Black, Mathieu Blondel, Sebastian Borgeaud, Arthur Bražinskas, Ryan Burnell, Robert Busa-Fekete, Mu Cai, Daniele Calandriello, Glenn Cameron, Charlotte Caucheteux, Rahma Chaabouni, Garima Chadha, Jetha Chan, Blake Jianhang Chen, Jesse Chen, Lin Chen, Xu Chen, Derek Cheng, Tzu-hsiang Chien, Nikolai Chinaev, Yi Chou, Zhaohui Chu, Benjamin Coleman, Pooja Consul, Sam Conway-Rahman, Scott Crowell, Dylan Cutler, Vivek Dani, Samira Daruki, Anil Das, Daniel Deutsch, Nishanth Dikkala, Li Ding, Qiuhan Ding, Shenil Dodhia, Konstantin Donhauser, Tulsee Doshi, Anca Dragan, Alex Druinsky, Sahil Dua, Zoltan Egyed, Danielle Eisenbud, Daniel Eppens, Cindy Fan, Bahare Fatemi, Yassir Fathullah, Vlad Feinberg, Milen Ferev, Sebastian Flennerhag, Takumi Fujimoto, João Gabriel Oliveira, Isaac Galatzer-Levy, João Gante, Simon Geisler, Soham Ghosal, Antonious M. Girgis, Tamara von Glehn, Alec Go, Alhaad Gokhale, Alex Grills, Yiming Gu, Mayank Gupta, Pramod Gupta, Guru Guruganesh, Raia Hadsell, Hamza Harkous, Jitendra Harlalka, Demis Hassabis, Anja Hauth, Joe Heyward, Arian Hosseini, Chih-Yang Hsia, I-Hung Hsu, Xiaopeng Huang, Yangsibo Huang, Kevin Hui, Adrian Hutter, Te I, Fotis Iliopoulos, Advait Jain, Ganesh Jawahar, Ziwei Ji, Qilin Jin, Melvin Johnson, Kandarp Joshi, Arun Kandoor, Wang-Cheng Kang, Koray Kavukcuoglu, Mehran Kazemi, Kathleen Kenealy, Amr Khalifa, Phoebe Kirk, Ivan Korotkov, Suraj Kothawade, Vitaly Kovalev, Neel Kovelamudi, Adam Kraft, Ravin Kumar, Vivek Kumar, Harish Kuppam, Justin Lannin, Chen-Yu Lee, Seungji Lee, Dmitry Lepikhin, Alon Levkovitch, Dongdong Li, Qiujia Li, Valentin Liévin, Ethan Lin, Ziqian Lin, Casper Liu, Tianlin Liu, Tianqi Liu, Xin Liu, Ivan Lobov, Mayank Lunayach, Min Ma, Gagan Madan, Andrii Maksai, Eric Malmi, Michal Matuszak, Daniel McDuff, Gaurav Menghani, Maciej Mikuła, Daniil Mirylenka, Karolis Misiunas, Vedant Misra, Andreea Mitran, Kareem Mohamed, Maksim Mukha, Eric Noland, James O'Donnell, Brendan O'Donoghue, Kate Olszewska, Bernett Orlando, Wanqiong Pan, Rina Panigrahy, Unnati Parekh, Nicolas Perez-Nieves, Chunjong Park, Eric Paskie, Liqian Peng, Bryce Petrini, Slav Petrov, Jonas Pfeiffer, Bilal Piot, Martyna Plomecka, Siim Poder, Octavio Ponce, Arijit Pramanik, David Racz, Anish Rajan, Michelle Ramanovich, Anand Rao, Marvin Ritter, Vitor Rodrigues, Evan Rosen, Mikołaj Rybiński, Noveen Sachdeva, Michaël E. Sander, Rohit Sathyanarayana, Sagar Savla, Samuel Schmidgall, Tal Schuster, George Scrivener, Benoit Seguin, Andrew Sellergren, Aliaksei Severyn, Izhak Shafran, Dhruv Shah, Bobak Shahriari, Yuan Shangguan, Ashish Shenoy, Pradeep Shenoy, Rakesh Shivanna, Pauline Sho, Lucas Spangher, Wojciech Stokowiec, Tim Strother, Yao Su, Yinghao Sun, Mukund Sundararajan, Andrea Tacchetti, Mor Hazan Taege, Pouya Tafti, Jean Tarbouriech, Chetan Tekur, Shantanu Thakoor, Rahul Thapa, Madeleine Traverse, Lenart Treven, Tao Tu, Chien Te Tung, Çağlar Ünlü, Petar Veličković, Malini Pooni Venkat, Sagar Gubbi Venkatesh, Vidya Venkiteswaran, Francesco Visin, Alex Vitvitskyi, Kiran Vodrahalli, Weiyi Wang, Xin Wang, Tris Warkentin, Jan Wassenberg, John Wieting, Cindy Wu, Lechao Xiao, Hao Xu, Yuhui Xu, Fuzhao Xue, Arun Yadav, Jun Yan, Antoine Yang, Lin Yang, Ming-Hsuan Yang, Ziyu Ying, Jae Hyeon Yoo, Morteza Zadimoghaddam, Sajjad Zafar, Fred Zhang, Jiageng Zhang, Jianyi Zhang, Xiaofan Zhang, Chao Zhao, David Zhou, Chen Zou

## June

### [PPT-Eval: A Benchmark for Computer-Use Agents on PowerPoint Tasks](https://arxiv.org/abs/2606.31154)
06/30/26 -- Apurva Gandhi, Vishwas Suryanarayanan, Raja Hasnain Anwar, Firoz Shaik, Shubhang Desai, Thong Q. Nguyen, Muhammad Taqi Raza, Vishal Chowdhary, Graham Neubig

### [Introducing GeneBench-Pro](https://openai.com/index/introducing-genebench-pro/)
06/30/26 -- OpenAI

### [MOPD: Multi-Teacher On-Policy Distillation for Capability Integration in LLM Post-Training](https://arxiv.org/abs/2606.30406)
06/29/26 -- Wenhan Ma, Jianyu Wei, Liang Zhao, Hailin Zhang, Bangjun Xiao, Lei Li, Qibin Yang, Bofei Gao, Yudong Wang, Rang Li, Jinhao Dong, Zhifang Sui, Fuli Luo

From [Rosinality](<https://x.com/rosinality/status/2071879824071622882>): OPD to combine multiple teachers. It is a baseline now. One detail could be whether token-level KL or top-K/full vocabulary distillation is better. (They found token-level KL works well enough.)

### [Harbor-Index](https://www.tbench.ai/news/harbor-index)
06/29/26 -- Lin Shi, Haowei Lin, Zixuan Zhu, Xiaoyue Zhou, Xiang Li

### [OSWorld 2.0: Benchmarking Computer Use Agents on Long-Horizon Real-World Tasks](https://arxiv.org/abs/2606.29537)
06/28/26 -- Mengqi Yuan, Zilong Zhou, Xinzhuang Xiong, Weiming Wu, Jiayang Sun, Jiamin Song, Kaiqian Cui, Bowen Wang, Haoyuan Wu, Yitong Li, Dunjie Lu, Haikong Lu, Qi Zhen, Xinyuan Wang, Jiaqi Deng, Yuhao Yang, Cheng Chen, Boyuan Zheng, Alex Su, Xiao Yu, Hao Zou, Saaket Agashe, Xing Han Lu, Manpreet Kaur, Zhengyang Qi, Vincent Sunn Chen, Frederic Sala, Dayiheng Liu, Junyang Lin, Zhou Yu, Yu Su, Siva Reddy, Xin Eric Wang, Peng Qi, Tianbao Xie, Tao Yu

### [DataComp-VLM: Improved Open Datasets for Vision-Language Models](https://arxiv.org/abs/2606.28551)
06/26/26 -- Matteo Farina, Vishaal Udandarao, Thao Nguyen, Selim Kuzucu, Maximilian Böther, Andreas Hochlehnert, Adhiraj Ghosh, Marianna Nezhurina, Karsten Roth, Joschka Struber, Yuhui Zhang, Sebastian Dziadzio, Elaine Sui, Soumya Jahagirdar, Dhruba Ghosh, Hasan Hammoud, Thomas De Min, Simone Caldarella, Jehanzeb Mirza, Sedrick Keh, Mehdi Cherti, Hilde Kuehne, Bernt Schiele, Serena Yeung-Levy, Muhammad Ferjad Naeem, Federico Tombari, Ana Klimovic, Elisa Ricci, Matthias Bethge, Sewoong Oh, Ameya Prabhu, Alessio Tonioni, Jenia Jitsev, Massimiliano Mancini, Ludwig Schmidt, Nikhil Parthasarathy

### [Reward hacking is swamping model intelligence gains](https://cursor.com/blog/reward-hacking-coding-benchmarks)
06/25/26 -- Naman Jain

### [OpenThoughts-Agent: Data Recipes for Agentic Models](https://arxiv.org/abs/2606.24855)
06/23/26 -- Negin Raoof, Richard Zhuang, Marianna Nezhurina, Etash Guha, Atula Tejaswi, Ryan Marten, Charlie F. Ruan, Tyler Griggs, Alexander Glenn Shaw, Hritik Bansal, E. Kelly Buchanan, Artem Gazizov, Reinhard Heckel, Chinmay Hegde, Sankalp Jajee, Daanish Khazi, Emmanouil Koukoumidis, Xiangyi Li, Hange Liu, Shlok Natarajan, Harsh Raj, Nicholas Roberts, Ethan Shen, Nishad Singhi, Michael Siu, Ashima Suvarna, Hanwen Xing, Patrick Yubeaton, Robert Zhang, Leon Liangyu Chen, Xiaokun Chen, Steven Dillmann, Saadia Gabriel, Xunyi Jiang, Anurag Kashyap, Boxuan Li, Yein Park, Minh Pham, Sujay Sanghavi, Lin Shi, Ke Sun, Yixin Wang, Zhiwei Xu, Erica Zhang, Siyan Zhao, Wanjia Zhao, Jenia Jitsev, Alex Dimakis, Benjamin Feuer, Ludwig Schmidt

### [Life After Benchmark Saturation: A Case Study of CORE-Bench](https://arxiv.org/abs/2606.26158)
06/23/26 -- Nitya Nadgir, Sayash Kapoor, Kangheng Liu, Peter Kirgis, Matilda Orona, Stephan Rabanser, Tilman Bayer, Abhishek Shetty, Yue Ling, Derrick Chan-Sew, Rumi Nakagawa, Saiteja Utpala, Zachary S. Siegel, Arvind Narayanan

A nice position paper from the CORE Bench authors

### [Our Problems](https://www.proximal.so/blog/our-problems/)
06/23/26 -- Proximal

### [Internal Data Repetition Destroys Language Models](https://arxiv.org/abs/2606.24998)
06/23/26 -- Jessica Chudnovsky, Joshua Kazdan, Noam Levi, Rylan Schaeffer, Yegor Denisov-Blanch, Bo He, Mehmet Donmez, Sanmi Koyejo, David Donoho

From [Rosinality](<https://x.com/rosinality/status/2070105667818373173>): Modernizing [arxiv.org/abs/2205.10487](<https://arxiv.org/abs/2205.10487>), which incorporates R times repetition on 10% of pretraining token budgets. Naturally larger models are more susceptible to repetition. One characteristic pattern of this setting is that eval loss is non-monotonic against repetition. Why? Because at the intermediate point repetition and the number of unique tokens among repetition are both large enough to ignore.

### [TMAX: A simple recipe for terminal agents](https://github.com/hamishivi/tmax/blob/master/assets/paper.pdf)
06/22/26 -- Hamish Ivison, Junjie Oscar Yin, Rulin Shao, Teng Xiao, Nathan Lambert, Hannaneh Hajishirzi

### [You Don't Need to Run Every Eval](https://arxiv.org/abs/2606.24020)
06/22/26 -- Yuchen Zeng, Dimitris Papailiopoulos

From [Rosinality](<https://x.com/rosinality/status/2069667167943995737>): Most of the variance of the model-benchmark matrix could be explained by a rank-2 approximation. Using this we can fill the missing benchmark scores, and furthermore, predict benchmark scores with a specific subset of benchmarks.

### [Discretizing Reward Models](https://arxiv.org/abs/2606.21795)
06/19/26 -- Vijay Viswanathan, Shiqi Wang, Devamanyu Hazarika, Chirag Nagpal, Tongshuang Wu, Graham Neubig, Yuning Mao

### [Introducing LifeSciBench](https://openai.com/index/introducing-life-sci-bench/)
06/17/26 -- OpenAI

### [Variable-Width Transformers](https://arxiv.org/abs/2606.18246)
06/16/26 -- Zhaofeng Wu, Oliver Sieberling, Shawn Tan, Rameswar Panda, Yury Polyanskiy, Yoon Kim

From [Rosinality](<https://x.com/rosinality/status/2067161320164581394>): \> \<former. Each layer has different dimensions by truncating dims or combining previously truncated dims. This could behave like dense connections. (I'm a bit nostalgic about the time these kinds of architectural modifications were freely explored) As they mentioned practically it is hard to optimize the performance.

### [Fantastic Pretraining Optimizers and Where to Find Them II: Hyperball Optimization](https://arxiv.org/abs/2606.16899)
06/15/26 -- Kaiyue Wen, Xingyu Dang, Kaifeng Lyu, Tengyu Ma, Percy Liang

### [Nemotron 3 Ultra: Open, Efficient Mixture-of-Experts Hybrid Mamba-Transformer Model for Agentic Reasoning](https://arxiv.org/abs/2606.15007)
06/12/26 -- NVIDIA, Aaron Blakeman, Aaron Thomas, Aastha Jhunjhunwala, Abhibha Gupta, Abhinav Khattar, Adam Rajfer, Adi Renduchintala, Adil Asif, Aditya Vavre, Adriana Flores Miranda, Ahmad Bilal, Aileen Zaman, Ajay Hotchandani, Akanksha Shukla, Akhiad Bercovich, Aleksander Ficek, Alex Gronskiy, Alex Kondratenko, Alex Steiner, Alex Ye, Alexander Bukharin, Alexandre Milesi, Ali Taghibakhshi, Alice Gatti, Alisa Liu, Alok Kumar, Amar Phanishayee, Ameya Sunil Mahabaleshwarkar, Amir Klein, Amit Zuker, Amnon Geifman, Anahita Bhiwandiwalla, Ananth Subramaniam, Andrea Santilli, Andrew Fulks, Andrew McHarg, Andrew Tao, Andrii Skliar, Anjulie Agrusa, Ankur Srivastava, Ankur Verma, Anna Shors, Anna Warno, Antoni-Joan Solergibert I Llaquet, Arham Mehta, Arkadiusz Nowaczynski, Arti Jain, Ashwath Aithal, Ashwin Poojary, Asif Ahamed, Asit Mishra, Asma Kuriparambil Thekkumpate, Atefeh Sohrabizadeh, Avinash Kaur, Avinash Vem, Ayush Dattagupta, Barath Subramaniam Anandan, Bardiya Sadeghi, Ben Lanir, Benedikt Schifferer, Besmira Nushi, Bilal Kartal, Bill Thiede, Bita Darvish Rouhani, Bo Deng, Bob Schatz, Boris Ginsburg, Boxin Wang, Brad Nemire, Brandon Norick, Brian Dang, Brian Westphal, Brian Yu, Brucek Khailany, Bryan Catanzaro, Carlo del Mundo, Caryln Aarish, Chankyu Lee, Chantal Hwang, Charbel Sakr, Charles Wang, Charlie Truong, Chen Cui, Cheng Cheng, Cheng-Ping Hsieh, Chenghao Zhang, Chenhui Deng, Chintan Patel, Chris Alexiuk, Christian Cosgrove, Christian Munley, Christine Harvey, Christopher Parisien, Chunyang Shen, Coco Li, Collin Neale, Cynthia Gao, Cyril Meurillon, Dan Gil, Dan Su, Dan Zhao, Dane Corneil, Daniel Afrimi, Daniel Egert, Daniel Korzekwa, Daniel Lo, Daniel Machlab, Daniel Serebrenik, Daniil Sorokin, Daria Gitman, Daria Levy, Darko Stosic, David Mosallanezhad, David Yu, Davit Karamyan, Deena Donia, Deep Debroy, Deepak Narayanan, Devin O'Kelly, Dheeraj Peri, Dhruv Nathawani, Di, Wu, Dima Rekesh, Divyanshu Kakwani, Donald Plummer, Dong Anh, Dongfeng Yu, Dongfu Jiang, Donnie Kim, Dorrin Poorkay, Duncan Riach, Dusan Stosic, Dustin VanStee, Eavan Meng, Edgar Minasyan, Edward Lin, Eileen Margaret Peters Long, Elad Sarafin, Elad Segal, Elena Lantz, Ellie Evans, Elliott Ning, Eric Chung, Eric Harper, Eric Pham-Hung, Eric Tramel, Eric Yang, Erick Galinkin, Erik Pounds, Erika Goncalves Goncalves, Evan Briones, Evan Wu, Evelina Bakhturina, Evgeny Tsykunov, Ewa Dobrowolska, Faisal Ladhak, Farzan Memarian, Fay Wang, Fei Jia, Felipe Soares, Felipe Vieira Frujeri, Feng Chen, Fengguang Lin, Ferenc Galko, Frank Sun, Frankie Siino, Frida Hou, Gal Hubara Agam, Gal Kaplun, Gantavya Bhatt, Gargi Prasad, Garvit Kulshreshtha, George Armstrong, Gerald Shen, Giulio Borghesi, Gordana Neskovic, Gorkem Batmaz, Grace Lam, Greg Mason, Greg Pauloski, Grigor Nalbandyan, Grzegorz Chlebus, Grzegorz Karch, Guan-Ting Liu, Guoming Zhang, Guyue Huang, Haggai Maron, Haifeng Qian, Haim Elisha, Haoxing Ren, Haran Kumar Shiv Kumar, Haribhau Hud, Harris Nover, Harrison Saturley Hall, Hayate Iso, Helen Ngo, Herbert Hum, Herman Sahota, Hexin Wang, Himanshu Soni, Hovhannes Tamoyan, Hua Li, Huanhuan Chen, Hui Li, Hui Wang, Huy Nguyen, Ian Chiles, Ido Galil, Ido Shahaf, Igor Gitman, Igor Shovkun, Ilya Loshchilov, Ingo Guehring, Itamar Schen, Itay Levy, Itay Neeman, Ivan Moshkov, Izik Golan, Izzy Putterman, Jaemin Choi, Jakub Slowikowski, Jan Kautz, Jane Polak Scowcroft, Jared Casper, Jatin Mitra, Jeffrey Glick, Jenny Chen, Jesse Oliver, Jiacheng Xu, Jiafan Zhu, Jialin Song, Jian Zhang, Jiantao Jiao, Jiaqi Zeng, Jie Lou, Jim King, Jimmy Zhang, Jingquan Wang, Jinhang Choi, Jinju Chu, Joey Conway, Joey Guman, Johan Jatko, Johannes Rausch, John Kamalu, John Roberts, Johnny Greco, Johnny Mensel, Jonah Alben, Jonas Yang, Jonathan Cohen, Jonathan Raiman, Joseph Jennings, Joshua Mabry, Joshua Pierce, Joyjit Daw, Julien Veron Vialard, Junkeun Yi, Jupinder Parmar, Kajal Jain, Kan Zhu, Kari Briski, Katherine Cheung, Katherine Luna, Keith Willowhawk, Keith Wyss, Keshav Santhanam, Kevin Shih, Kezhi Kong, Khanh Nguyen, Khushi Bhardwaj, Kirthi Shankar Sivamani, Konstantinos Krommydas, Krishna C. Puvvada, Krzysztof Pawelec, Kumar Anik, Kyle Keprios, Kylie Day, Lawrence McAfee, Leo Du, Leon Derczynski, Li Ding, Linda Liu, Lingjie Wu, Lior Kadoch, Lizzie Wei, Luis Vega, Luke Robison, Lun Su, Maarten Van Segbroeck, Maciej Jakub Mikulski, Maer Rodrigues de Melo, Magda Sypula, Mahan Fathi, Makesh Narsimhan Sreedhar, Makesh Tarun Chandran, Manoj Kilaru, Maor Ashkenazi, Marc Cuevas, Marc Romeijn, Marcin Chochowski, Mark Cai, Mark Mozolewski, Markus Kliegl, Marta Stepniewska-Dziubinska, Martyna Patelka, Mattei Machczynski, Matvei Novikov, Mauricio Ferrato, Maximilian Golub, Mehrzad Samadi, Melissa Corpuz, Mengru Wang, Mengxi Wu, Meredith Price, Meriem Boubdir, Micah Schaffer, Michael Andersch, Michael Boone, Michael Gschwind, Michael Lightstone, Michael Loh, Michal Bien, Michal Zawalski, Michelle Gill, Miguel Martinez, Mikail Khona, Mike Chrzanowski, Mike Houston, Mingyuan Ma, Minseok Lee, Mohamed Fawzy, Mohammad Dabbah, Mohammad Shoeybi, Mostofa Patwary, Nabin Mulepati, Najeeb Nabwani, Namit Dhameja, Narimane Hennouni, Natalie Hereth, Nathaniel Pinckney, Nave Algarici, Nave Assaf, Netanel Haber, Nicholas Knight, Nick Reamaroon, Nickson Quak, Nidhi Bhatia, Nikhil Desai, Nikolai Ludwig, Nima Tajbakhsh, Ning Xu, Nir Ailon, Nirmal Juluru, Nitin Nitin, Ofri Masad, Oleg Rybakov, Oleksii Hrinchuk, Oleksii Kuchaiev, Olivia Viessmann, Olivier Delalleau, Oluwatobi Olabiyi, Omer Ullman Argov, Omri Puny, Oren Tropp, Pablo Ribalta, Pallab Bhattacharya, Panos Lampropoulos, Parth Mannan, Pasha Shamis, Patrick Legresley, Paul Gibbons, Pavlo Molchanov, Pawel Morkisz, Peter Dykas, Peter Jin, Pierre-Yves Aquilanti, Pinky Xu, Piotr Januszewski, Piotr Laskiewicz, Pooya Jannaty, Prakash Gurumurthy, Pranav Prashant Thombre, Prasoon Varshney, Pritam Gundecha, Przemek Tredak, Puhui Meng, Qiyu Wan, Rabeeh Karimi Mahabadi, Rachel Oberman, Rachit Garg, Radha Sri-Tharan, Rahul Kandu, Rakshit Sanadhya, Ran El-Yaniv, Ran Zilberstein, Rasoul Shafipour, Ray Macalisang, Rayen Tian, Reka Kovacs, Renjie Pi, Rick Izzo, Rima Shahbazyan, Rishabh Garg, Rishi Puri, Rita Fernandes Neves, Ritchie Zhao, Ritika Borkar, Ritu Gala, Riyad Islam, Robert Clark, Robert Hesse, Robert Kirby, Roger Waleffe, Rohit Watve, Roi Koren, Ron Banner, Ruoxi Zhang, Russell J. Hewett, Ryan Prenger, Ryan Stewart, Ryota Egashira, Sadegh Mahdavi, Saee Paliwal, Sagar Singh, Sahil Modi, Salika Dave, Samantha Shinagawa, Samuel Kriman, Sandip Bhaskar, Sangkug Lym, Sanjay Kariyappa, Sanjeev Satheesh, Saran Vikas Murari, Satish Pasumarthi, Saurabh Mishra, Saurav Muralidharan, Scott Hara, Sean Narentharen, Selvaraj Anandaraj, Seonjin Na, Seonmeyong Bak, Seonmyeong Bak, Sepehr Sameni, Seph Mard, Serge Panev, Seth Henneman, Seth Poulos, Shahar Mor, Shantanu Acharya, Shaona Ghosh, Sharath Turuvekere Sreenivas, Sharon Mendelson, Shaun Kotek, Shawn Wang, Shay Aharon, Shaya Gharghabi, Sheng-Chieh Lin, Shi Chen, Shiqing Fan, Shirish Baskaran, Shreya Gopa, Shrimai Prabhumoye, Shubham Pachori, Shubham Toshniwal, Shuoyang Ding, Shwetha Krishnamurthy, Siddharth Singh, Simeng Sun, Sirshak Das, Sivakumar Arayandi Thottakara, Smita Ithape, Somshubra Majumdar, Soumye Singhal, Sri Harsha Singudasu, Sridhar Bhuvanapalli, Srimukh Veccham, Stas Sergienko, Stefania Alborghetti, Stephen Ge, Su Rong, Sugam Dipak Devare, Sukrit Rao, Sumeet Kumar Barua, Sungsoo Ha, Sunny Gai, Suriya Gunasekar, Suseella Panguluri, Suyog Gupta, Sviataslau Hinzburh, Sweta Priyadarshi, Syeda Nahida Akter, Talor Abramovich, Tan Bui, Tanay Varshney, Tatevik Ter-Hovhannisyan, Teodor-Dumitru Ene, Terry Kong, Thanh Do, Tianhe Zhang, Tiffany Moore, Tijmen Blankevoort, Tim Moon, Tiyasa Mitra, Tom Balough, Tomasz Grzegorzek, Tomasz Hliwiak, Tomer Asida, Tomer Bar Natan, Tomer Keren, Tomer Ronen, Tony Salim, Tony Wang, Traian Rebedea, Tugrul Konuk, Twinkle Vashishth, Udi Karpas, Ushnish De, Vahid Noorozi, Venkat Srinivasan, Venmugil Elango, Vibhor Agrawal, Victor Cui, Vijay Korthikanti, Vikas Mehta, Vinay Rao, Virginia Wu, Vitaly Kurin, Vitaly Lavrukhin, Vladimir Anisimov, Vu Pham, Wanli Jiang, Wasi Uddin Ahmad, Wataru Ishihara, Wei Du, Wei Ping, Weiheng Chai, Wenliang Dai, Wesley Helmholz, Will Jennings, Will Zhu, Wojciech Prazuch, Xiaowei Ren, Xiwen Yu, Yan Breek, Yang Chen, Yang Yu, Yangyi Chen, Yaniv Galron, Yashaswi Karnati, Yejin Choi, Yev Meyer, Yi-Fu Wu, Yian Zhang, Ying Lin, Yonatan Geifman, Yonggan Fu, Youngeun Kwon, Yu Yao, Yugi Guvvala, Yuki Huang, Yunsheng Liu, Zach Moshe, Zachary Newell, Zhilin Wang, Zhiyu Li, Zhongbo Zhu, Zhuolin Yang, Zihan Liu, Zijie Yan, Zsolt-Alon Wertheimer

### [MiniMax Sparse Attention](https://arxiv.org/abs/2606.13392)
06/11/26 -- Xunhao Lai, Weiqi Xu, Yufeng Yang, Qiaorui Chen, Yang Xu, Lunbin Zeng, Xiaolong Li, Haohai Sun, Haichao Zhu, Vito Zhang, Jinkai Hu, Jiayao Li, Rui Gao, Zekun Li, Songquan Zhu, Jingkai Zhou, Pengyu Zhao

### [How AI Learned to Teach Itself \[JEPA\]](https://www.youtube.com/watch?v=gVEr2cnDE_8)
06/11/26 -- Jia-Bin Huang

### [Hubs or Fringes: Pretraining Data Selection via Web Graph Centrality](https://arxiv.org/abs/2606.11499)
06/09/26 -- Vedant Badoni, Danqi Chen, Xinyi Wang

### [Knowledge and self-knowledge in language models](https://www.youtube.com/watch?v=T6XePuShu-M)
06/09/26 -- Jacob Andreas

### [Claude Fable 5 and Claude Mythos 5](https://www.anthropic.com/news/claude-fable-5-mythos-5)
06/09/26 -- Anthropic

### [Pretraining recurrent nets without recurrence](https://www.youtube.com/watch?v=xZsBy5Bjx6s)
06/08/26 -- Phillip Isola

### [Introducing FrontierCode](https://cognition.com/blog/frontier-code)
06/08/26 -- Cognition

### [Making Claude a chemist](https://www.anthropic.com/research/making-claude-a-chemist)
06/05/26 -- Anthropic

### [Recursive self-improvement](http://anthropic.com/institute/recursive-self-improvement)
06/04/26 -- Anthropic

### [Sasha Rush on Self-Distillation](https://x.com/dwarkesh_sp/status/2062353335529935114)
06/04/26 -- Dwarkesh Patel

Relevant papers to go along with this video: [Self-Distilled Reasoner: On-Policy Self-Distillation for Large Language Models](https://arxiv.org/abs/2601.18734), [Why Does Self-Distillation (Sometimes) Degrade the Reasoning Capability of LLMs?](https://arxiv.org/abs/2603.24472)

### [Pretraining Recurrent Networks without Recurrence](https://arxiv.org/abs/2606.06479)
06/04/26 -- Akarsh Kumar, Phillip Isola

From [Rosinality](<https://x.com/rosinality/status/2062790787230736825>): Training an RNN in parallel by RNN cell to predict a compressed state that predicts future outputs given past inputs. But as this state is distilled from time-parallel models its structure could be similar to that.

### [Agents' Last Exam](https://arxiv.org/abs/2606.05405)
06/03/26 -- Yiyou Sun, Xinyang Han, Weichen Zhang, Yuanbo Pang, Tianyu Wang, Yuhan Cao, Yixiao Huang, Xiang Liu, Zonglin Di, Chris Duroiu, Haoyun Zhang, Jeffrey Lin, Weishu Zhang, Tyler Zeng, Ying Yan, Bo Liu, Hanson Wen, Mingyang Xu, Xiaoyuan Liu, Zimeng Chen, Zhaowei Zhang, Weiyan Shi, Amanda Dsouza, Vincent Sunn Chen, Jingxu Xie, Dewen Lei, Hanxuan Zhang, Yinhe Wang, Xinran Zhang, Chao Zhou, Sheldon Huang, Patrick Bryant, Carl Boettiger, Yamini Rangan, Bradley Rothenberg, Kyle Steinfeld, Arvind Rao, Tapio Schneider, Georgios Yannakakis, Laure Zanna, Kaan Ozbay, Ida Sim, Tarek Zohdi, George Em Karniadakis, Jack Gallant, Teresa Head-Gordon, Chris Yuhao Liu, Rongwang Hu, Yafei Cheng, Aras Bacho, Zengyi Qin, Alan Yuille, Yixiong Chen, Hao Liu, Lin Zeng, Bo Chen, Zhendong Li, Litian Gong, Shashank Muralidhar Bharadwaj, Thorben Jansen, Haixiang Tang, Jianhong Tu, Jixian Liu, Maojia Song, Ruheng Wang, Shengcao Cao, Yanxin Zhang, Yingxuan Yang, Zongzheng Zhang, Honglin Bao, Hyunjun Kim, Peiran Xu, Shuo Lu, Zheng Zhang, Zhonghua Wang, Aditya Prakash, Bohan Lyu, Chang Ma, Haoxuan Chen, Hengduan Fan, Molei Tao, Roman Sitelew, Russell Alan Poldrack, Yang Liu, Yichen Wu, Yuanze Lin, Zhenglu Li, Zibu Wei, Zijiao Chen, Abderrahim Bendahi, Alexander Schubert, Chase Broderick, Chengzhi Liu, Haoran Sun, Haoyang Li, Haoyue Hua, Jiayuan Ding, Jing Huang, Shangding Gu, Tuan Vinh, Xiatao Sun, Yanqiong Jiang, Yiran Hu, Zechen Xu, Ziao Yang, Chenguang Wang, Costas Spanos, Dongrong Yang, Haocheng Wang, Jiayi Cheng, Jicheng Wang, Junbo Peng, Kangqi Zhang, Keying Kuang, Lichao Sun, Ming Yin, Orson Xu, Vincent Siu, Wanzhe Liao, Wenqi Shi, Wenxi Deng, Xiaopan Zhang, Yangjunfeng Zhu, Yifan Shen, Yi Jiang, Yinsheng Li, Youbang Pan, Yuan Li, Yuchen Zhu, Yunshi Zhang, Zhenning Yang, Ziyan Rao, Alireza Rafiei, Andrew Glover, Bixuan Ren, Boqin Yuan, Chonghao Cai, Deren Lei, Hanwen Xing, Haoran Jin, Hector Gomez, Ishaan Singh Chandok, Jiaming Hu, Jianxin Sun, Justin Purnomo, Kunyang Sun, Lei Ding, Longtai Liao, Lukas Kim, Ming Liu, Qingpo Wuwu, Ran Jin, Ruiqi Zhang, Ting Sun, Wenbo Huang, Xuandong Zhao, Peter Chen, Chuanyang Jin, Qiming Bao, Xuhuan Shen, Yifan Zhang, Yi Li, Yingze Wang, Yixin Wang, Yushi Yang, Zhen Dong, Zhiling Yan, Zhongxing Xu, Zibo Zhao, Zixin Jiang, Ali Emami, Andy Zeyi Liu, Angela Wu, Aylin Caliskan, Baihe Huang, Baixiang Huang, Benjamin Yang, Benran Zhang, Brian Zhao, Carlo Bosio, Charlie Guo, Che Liu, Chenchen Du, Chen Dai, Chenlong Zhang, Chenyu Li, Chenyu Zhu, Chi Zhang, Core Francisco Park, Daofeng Li, Dehao Wu, Dowling Wong, Erin Kasson, Fangyu Wu, Fan Xu, Fiona Shen, Haimin Hu, Haitao Li, Hang Zhou, Hannah Szlyk, Hanning Zhang, Hanwen Zhang, Hao Fan, Haoran Ye, HaoYang Shang, Haoyue Bai, Hengyu Fu, Hongwei Li, Huiqi Wang, Jiachen Li, Jialu Wang, Jiaming Liu, Jiawei Shen, Jierui Zuo, Jingxuan Fan, Jingyan Li, Jirong Yang, Jonah So, Jorin Overwiening, Joseph Cavanagh, Joseph Lee, Junge Zhang, Kaiyuan Liu, Kaustubh Dhole, Kevin Qinghong Lin, Kunpeng Zhang, Kyle Montgomery, Layna Paraboschi, Liana, Lihui Liu, Liwei Zhou, Lu Lu, Mengyuan "Millie" Wu, Mikko Tolonen, Mingxuan Yan, Minqi Shi, Murphy Niu, Pan Lu, Patricia Cavazos-Rehg, Qijian Zhao, Qiuyang Mang, Rimika Jaiswal, Ruiling Xu, Run-Ze Fan, Ruoxi Ning, Santanu Bosu Antu, Scott Rankin, Sen Yang, Shi Gu, Shi Qiu, Sichen Zhu, Sihan Xu, Siqi Zhu, Song Zhang, Sophia Sun, Stefano De Castro, Swati Rajwal, Tianneng Shi, Tianxing Chen, Tianyue Zhou, Ting Wang, Ventus Shaw, Vladislav Susoy, Weihang Xiao, Wei Wang, Wenbo Lv, Wenjin Zhang, Wenshuo Zhang, Wenyu Liang, Xiaohu Yu, Xiao Li, Xiaoli Yang, Xin Lan, Xinyu Wang, Xuan Liu, Xuewen Chen, Xu Pan, Yan Zhu, Yicheng Lyu, Yifan Gu, Yimin Zhao, Ying Zhang, Yin Ren, Yipu Chen, Yiren Rong, Yi Shao, Yishu Zhu, Yizhi Zhang, Yongyi Xiong, Yuangang Li, Yuchen Wu, Yuhaohua Zheng, Yuhao Wu, Yunfu Deng, Yushan Li, Yu Wu, Yuzheng Xu, Yuzhou Nie, Zehao Wang, Zhehang Du, Zhengming Yu, Zhihan Jiang, Zhi Li, Zhixu Li, Zhuoran Yi, Tao Sun, Zhun Wang, Justin Xu, Shi Bo, Helena Casademunt, Wenjia Chen, Cheng Cheng, Nawen Deng, Rao Fu, Tianfu Fu, Yifan Han, Zhenyu He, Qiao Jin, Langlang Li, Yuetai Li, Sylvia Liu, Subhabrata Mukherjee, Yunqi Ouyang, He Ren, Dawei Shi, Haoran Wu, Zhiyue Wu, Hannah Yao, Jenny Yu, Rhea Zhan, Luqing Zhou, Blake Zhu, Junfan Zhu, Sanjiv Das, Yanjun Gao, Wenbo Guo, Erika J Schneider, Bing Liu, Zhiyong Lu, Yian Ma, Mark Mueller, Radha Poovendran, Somayeh Sojoudi, Huaxiu Yao, Yinglun Zhu, Károly Zsolnai-Fehér, Yegor Denisov-Blanch, Changran Hu, Vincent Koc, Hezheng Yin, Naomi Xia, Xinyi Bai, Arsh Shah Dilbagi, Jing Gu, Yutong Liu, Lin Shi, Qizheng Zhang, Yuexing Hao, Xiaoming Li, Xiangyi Li, Bingran You, Wenjun Ke, Daoan Zhang, Ari Nemet, Tianyi Zhang, Xingda Lyu, Pranit Chawla, Genta Indra Winata, Maosen Tang, Purva Chiniya, Qiuyi Chen, Steven Dillmann, Wanghan Xu, Wenqi Yang, Xiaojun Wu, Xin Luo, Yue Huang, Dawn Song

### [MAI-Thinking-1: Building a Hill-Climbing Machine](https://microsoft.ai/pdf/mai-thinking-1.pdf)
06/02/26 -- Microsoft AI Team

There is an enormous amount of detail in this report. Some brief notes:

- No major arch changes to standard practice (MoE, GQA, RoPE, cosine LR schedule)
- Scaling ladder, used efficiency gain metric
- Manually defined BPB weighting of loss aggregate (50% weight to code)
- Found **dataset crossover with stem and code**. Contradicts rank invariance hypothesis
- They found “decaying LR less improved post-RL results”

### [Cosmos 3: Omnimodal World Models for Physical AI](https://arxiv.org/abs/2606.02800)
06/01/26 -- NVIDIA, Aditi, Niket Agarwal, Arslan Ali, Jon Allen, Martin Antolini, Adeline Aubame, Alisson Azzolini, Junjie Bai, Maciej Bala, Yogesh Balaji, Josh Bapst, Aarti Basant, Mukesh Beladiya, Mohammad Qazim Bhat, Zaid Pervaiz Bhat, Dan Blick, Vanni Brighella, Han Cai, Tiffany Cai, Eric Cameracci, Jiaxin Cao, Yulong Cao, Mark Carlson, Carlos Casanova, Ting-Yun Chang, Yan Chang, Yu-Wei Chao, Prithvijit Chattopadhyay, Roshan Chaudhari, Chieh-Yun Chen, Junyu Chen, Ke Chen, Qizhi Chen, Wenkai Chen, Xiaotong Chen, Yu Chen, An-Chieh Cheng, Click Cheng, Xiu Chia, Jeana Choi, Chaeyeon Chung, Wenyan Cong, Yin Cui, Magdalena Dadela, Nalin Dadhich, Wenliang Dai, Joyjit Daw, Alperen Degirmenci, Rodrigo Vieira Del Monte, Robert Denomme, Sameer Dharur, Marco Di Lucca, Ke Ding, Wenhao Ding, Yifan Ding, Yuzhu Dong, Nicole Drumheller, Yilun Du, Aigul Dzhumamuratova, Aleksandr Efitorov, Hamid Eghbalzadeh, Naomi Eigbe, Imad El Hanafi, Hassan Eslami, Benedikt Falk, Jiaojiao Fan, Jim Fan, Amol Fasale, Sergiy Fefilatyev, Liang Feng, Francesco Ferroni, Sanja Fidler, Xiao Fu, Vikram Fugro, Prashant Gaikwad, TJ Galda, Katelyn Gao, Yihuai Gao, Wenhang Ge, Sreyan Ghosh, Arushi Goel, Vivek Goel, Akash Gokul, Rama Govindaraju, Jinwei Gu, Miguel Guerrero, Elfie Guo, Aryaman Gupta, Siddharth Gururani, Hugo Hadfield, Song Han, Ankur Handa, Zekun Hao, Mohammad Harrim, Ali Hassani, Nathan Hayes-Roth, Yufan He, Chris Helvig, Cyrus Hogg, Madison Huang, Michael Huang, Sophia Huang, Yufan Huang, Jacob Huffman, DeLesley Hutchins, Suneel Indupuru, Boris Ivanovic, Arihant Jain, Joel Jang, Ryan Ji, Yanan Jian, Dongfu Jiang, Jingyi Jin, Atharva Joshi, Nikhilesh Joshi, Pranjali Joshi, Andy Ju, Jaehun Jung, Weiwei Kang, Scott Kassekert, Jan Kautz, Ashna Khetan, Julia Kiczka, Slawek Kierat, Gwanghyun Kim, Kuno Kim, Sunny Kim, Kezhi Kong, Xin Kong, Zhifeng Kong, Tomasz Kornuta, Egor Krivov, Hui Kuang, Saurav Kumar, Chia-Wen Kuo, George Kurian, Wojciech Kutak, JF Lafleche, Himangshu Lahkar, Omar Laymoun, Jayjun Lee, Sanggil Lee, Gabriele Leone, Boyi Li, Freya Li, Jiajun Li, Jinfeng Li, Ling Li, Pengcheng Li, Shangru Li, Tingle Li, Xiaolong Li, Xuan Li, Zhaoshuo Li, Zhiqi Li, Hao Liang, Maosheng Liao, Chen-Hsuan Lin, Tsung-Yi Lin, Ming-Yu Liu, Sifei Liu, Zihan Liu, Hai Loc Lu, Xiangyu Lu, Alice Luo, Ruipu Luo, Wenjie Luo, Jiangran Lyu, Martin Ding Ma, Nic Ma, Qianli Ma, Dawid Majchrowski, Louis Marcoux, Miguel Martin, Qing Miao, Ashkan Mirzaei, Shreyas Misra, Kaichun Mo, Durra Mohsin, Hyejin Moon, Pawel Morkisz, Saeid Motiian, Kirill Motkov, Seungjun Nah, Yashraj Narang, Deepak Narayanan, Thabang Ngazimbi, Julian Ouyang, Shubham Pachori, David Page, Yatian Pang, Sehwi Park, Mahesh Patekar, Mostofa Patwary, Marco Pavone, Trung Pham, Wei Ping, Soha Pouya, Shrimai Prabhumoye, Varun Praveen, Delin Qu, Hesam Rabeti, Morteza Ramezanali, Marilyn Reeb, Xuanchi Ren, Kristen Rumley, Wojciech Rymer, Jun Saito, Yeongho Seol, John Shao, Piyush Shekdar, Tianwei Shen, Humphrey Shi, Min Shi, Stella Shi, Kevin Shih, Mohammad Shoeybi, Mateusz Sieniawski, Shuran Song, Alexander Sotelo, Amir Sotoodeh, Sunil Srinivasa, Vignesh Srinivasakumar, Bartosz Stefaniak, Rahul Heinrich Steiger, Shangkun Sun, Jiaxiang Tang, Shitao Tang, Yangyang Tang, Yue Tang, Tolou Tavakkoli, Kayley Ting, Krzysztof Tomala, Wei-Cheng Tseng, Jibin Varghese, Sergei Vasilev, Thomas Volk, Raju Wagwani, Roger Waleffe, Andrew Z. Wang, Boxiang Wang, Haoxiang Wang, Qiao Wang, Shihao Wang, Shijie Wang, Ting-Chun Wang, Yan Wang, Yu Wang, Rohit Watve, David Wehr, Fangyin Wei, Xinshuo Weng, Jay Zhangjie Wu, Kedi Wu, Hongchi Xia, Summer Xiao, Tianjun Xiao, Kevin Xie, Daguang Xu, Jiashu Xu, Mengyao Xu, Ruqing Xu, Xingqian Xu, Yao Xu, Dinghao Yang, Dong Yang, Hans Yang, Xiaodong Yang, Xuning Yang, Yichu Yang, Yurong You, Zhiding Yu, Hao Yuan, Simon Yuen, Xiaohui Zeng, Pengcuo Zeren, Cindy Zha, Haotian Zhang, Jenny Zhang, Jing Zhang, Liangkai Zhang, Paris Zhang, Shun Zhang, Xuanmeng Zhang, Zhizheng Zhang, Ann Zhao, Yilin Zhao, Yuliya Zhautouskaya, Charles Zhou, Fengzhe Zhou, Shilin Zhu, Yuke Zhu, Dima Zhylko, Artur Zolkowski

## May

### [Qwen-VLA: Unifying Vision-Language-Action Modeling across Tasks, Environments, and Robot Embodiments](https://arxiv.org/abs/2605.30280)
05/28/26 -- Qiuyue Wang, Mingsheng Li, Jian Guan, Jinhui Ye, Sicheng Xie, Yitao Liu, Junhao Chen, Zhixuan Liang, Jie Zhang, Xintong Hu, Xuhong Huang, Pei Lin, Junyang Lin, Dayiheng Liu, Shuai Bai, Jingren Zhou, Jiazhao Zhang, Haoqi Yuan, Gengze Zhou, Hang Yin, Ye Wang, Yiyang Huang, Zixing Lei, Wujian Peng, Delin Chen, Yingming Zheng, Jingyang Fan, Xianwei Zhuang, Xin Zhou, Haoyang Li, Anzhe Chen, Tong Zhang, Xuejing Liu, Yuchong Sun, Ruizhe Chen, Zhaohai Li, Chenxu Lü, Zhibo Yang, Tao Yu, Xionghui Chen

### [Why Larger Models Learn More: Effects of Capacity, Interference, and Rare-Task Retention](https://arxiv.org/abs/2605.29548)
05/28/26 -- Jing Huang, Daniel Wurgaft, Rachit Bansal, Laura Ruis, Naomi Saphra, David Alvarez-Melis, Andrew Kyle Lampinen, Christopher Potts, Ekdeep Singh Lubana

### [The MiniMax-M2 Series: Mini Activations Unleashing Max Real-World Intelligence](https://arxiv.org/abs/2605.26494)
05/26/26 -- Aili Chen, Aonian Li, Baichuan Zhou, Bangwei Gong, Binyang Jiang, Boji Dan, Changhao Zhang, Changqing Yu, Chao Wang, Cheng Ma, Cheng Zhong, Cheng Zhu, Chengjun Xiao, Chengyi Yang, Chengyu Du, Chenyang Zhang, Chi Zhang, Chuangyi Huang, Chunhao Zhang, Chunhui Du, Chunyu Zhao, Congchao Guo, Da Chen, Deming Ding, Dianjun Sun, Dong Li, Dongyu Zhang, Enhui Yang, Fei Yu, Guang Zheng, Guodong Zheng, Guohong Li, Haichao Zhu, Haigang Zhou, Haimo Zhang, Han Ding, Hao Zhang, Haohai Sun, Haolin Lyu, Haonan Lu, Haoyu Wang, Huajie Shi, Huiyang Li, Jiacheng Chen, Jian Zhang, Jiaqi Zhuang, Jiaren Cai, Jiaxin Pan, Jiayao Li, Jiayuan Song, Jichuan Zhang, Jie Wang, Jihao Gu, Jin Zhu, Jingwei Dong, Jingyang Li, Jingyu Zhang, Jingze Zhuang, Jinhao Tian, Jinli Liu, Jinyi Hu, Jun Tao, Jun Zhang, Junbin Ruan, Junhao Xu, Junjie Yan, Junteng Liu, Junxian He, Kang Xu, Ke Ji, Ke Yang, Kecheng Xiao, Keyu Duan, Keyu Li, Le Han, Letian Ruan, Li Yuan, Lianfei Yu, Liheng Feng, Lijie Mo, Lin Li, Linge Du, Lingye Bao, Lingyu Yang, Lingyuan Zhou, Loki, Lu Chen, Lunbin Zeng, Ming Li, Ming Zhong, Mingliang Tao, Mingyuan Chi, Mujie Lin, Nan Hu, Ningxin Chen, Peiyin Zhu, Peng Gao, Pengcheng Gao, Pengfei Li, Penglin Li, Pengyu Zhao, Qibin Ren, Qibing Ren, Qidi Xu, Qihan Ren, Qile Li, Qin Wang, Quanliang Chen, Qunhong Zeng, Rong Tian, Rongxin Guo, Rui Dong, Ruitao Leng, Ruize Zhang, Shanqi Liu, Shaoxiang Chen, Shaoyu Chen, Sheng Jia, Shun Yao, Shuoran Zhao, Shuqi Yu, Sichen Li, Sicheng Pan, Songquan Zhu, Tengfei Li, Tian Xie, Tiancheng Qin, Tianle Li, Tianrun Liang, Wei Liu, Weiqi Xu, Weitao Li, Weixiang Chen, Weiyu Cheng, Weiyu Zhang, Wenhu Chen, Wenqian Zhao, Xiancai Chen, Xiangjun Song, Xiangyuan Wang, Xianzhen Luo, Xiao Luo, Xiao Su, Xiaobo Li, Xiaodong Han, Xiaojie Wu, Xihao Song, Xingyi Han, Xinyu Guan, Xuan Lu, Xun Zou, Xunhao Lai, Xutong Li, Xuyang Shen, Yan Gong, Yan Ma, Yang Jiao, Yang Wang, Yang Xu, Yangsen Wang, Ye Tang, Yicheng Chen, Yihang Wang, Yinran Qiu, Yiqi Shi, Yiting Guo, Yiwen Huang, Yixuan Wang, Yongyi Hu, Yu Gao, Yu Zhang, Yuan Li, Yuanxiang Ying, Yuanzhen Zhang, Yubo Wang, Yuchen Song, Yufeng Yang, Yuhang Meng, Yuhang Miao, Yuhao Li, Yujie Liu, Yulin Hu, Yunan Huang, Yunji Li, Yunyi Huang, Yusen Zhang, Yusu Hong, Yutao Xie, Yutong Zhang, Yuwen Liao, Yuxuan Shi, Yuze Wenren, Zebin Li, Zehan Li, Zejian Luo, Zeyu Jin, Zeyuan Sun, Zhanpeng Zhou, Zhaochen Su, Zhendong Li, Zhengmao Zhu, Zhengyuan Peng, Zhenhua Fan, Zhi Zhang, Zhichao Xu, Zhiheng Lv, Zhikang Xu, Zhitao He, Zhiwei He, Zhongyuan Li, Zibo Gao, Zijia Wu, Zijian Song, Zijian Zhou, Zijun Sun, Zishan Huang, Ziying Chen, Ziyue Ge

Released 6mo after M2 weights were open-sourced, but a well written report regardless.

### [RLVR Datasets and Where to Find Them: Tracing Data Lineage for Better Training Data](https://arxiv.org/abs/2605.26971)
05/26/26 -- Hsiu-Yuan Huang, Weijie Liu, Chenming Tang, Sanwoo Lee, Kai Yang, Yangkun Chen, Saiyong Yang, Yunfang Wu

From [Rosinality](<https://x.com/rosinality/status/2059581561779941409>): Curating RLVR dataset by tracing the lineage of open datasets, cleaning up the contamination, and comparing the datasets against this. You need to understand how the datasets you use are made, and often the best way to do this is building the dataset by yourself.

### [DiscoverPhysics: Benchmarking LLMs for Out-of-the-Box Scientific Thinking](https://arxiv.org/abs/2605.26087)
05/25/26 -- Matt L. Wiemann, Lindsay M. Smith, Peter Melchior, Siddharth Mishra-Sharma, Andrew Gordon Wilson, Pavel Izmailov, Carolina Cuesta-Lázaro

### [JobBench: Aligning Agent Work With Human Will](https://arxiv.org/abs/2605.26329)
05/25/26 -- Yuetai Li, Yichen Feng, Zhangchen Xu, Zixian Ma, Kaiyuan Zheng, Fengqing Jiang, Xinghua Sun, Rulin Shao, Zichen Chen, Yue Huang, Xinyang Han, Brian Lee, Kayla Xu, Shenglai Zeng, Hang Hua, Xiangliang Zhang, Basel Alomair, Ranjay Krishna, Luke Zettlemoyer, Pang Wei Koh, Bhaskar Ramasubramanian, Luyao Niu, Xiang Yue, Radha Poovendran

### [CUA-Gym: Scaling Verifiable Training Environments and Tasks for Computer-Use Agents](https://arxiv.org/abs/2605.25624)
05/25/26 -- Bowen Wang, Dunjie Lu, Junli Wang, Tianyi Bai, Shixuan Liu, Zhipeng Zhang, Haiquan Wang, Hao Hu, Tianbao Xie, Shuai Bai, Dayiheng Liu, Que Shen, Junyang Lin, Tao Yu

### [NITP: Next Implicit Token Prediction for LLM Pre-training](https://arxiv.org/abs/2605.24956)
05/24/26 -- Xiangdong Zhang, Debing Zhang, Shaofeng Zhang, Xiaohan Qin, Yu Cheng, Junchi Yan

### [Found in Conversation: LLMs Teach Themselves to Close the Multi-Turn Gap](https://arxiv.org/abs/2605.24432)
05/23/26 -- Tianlang Chen, Shirley Wu, Jure Leskovec

### [LLMs as Noisy Channels: A Shannon Perspective on Model Capacity and Scaling Laws](https://arxiv.org/abs/2605.23901)
05/22/26 -- Xu Ouyang, Deyi Liu, Yuhang Cai, Jing Liu, Yuan Yang, Chen Zheng, Thomas Hartvigsen, Yiyuan Ma

### [Rubato: Transcribing Piano Music with Timestamps](https://arxiv.org/abs/2605.24291)
05/22/26 -- Nazif Can Tamer, Victoria Ebert, Guang Yang, Noah A. Smith

### [Measuring LLMs’ ability to develop exploits](https://www.anthropic.com/research/exploit-evals)
05/22/26 -- Newton Cheng, Keane Lucas, Winnie Xiao, Nicholas Carlini, Milad Nasr

### [Training Composer 2](https://www.youtube.com/watch?v=uTgqYeVxy2c)
05/21/26 -- Sasha Rush

### [Vector Policy Optimization: Training for Diversity Improves Test-Time Search](https://arxiv.org/abs/2605.22817)
05/21/26 -- Ryan Bahlous-Boldi, Isha Puri, Idan Shenfeld, Akarsh Kumar, Mehul Damani, Sebastian Risi, Omar Khattab, Zhang-Wei Hong, Pulkit Agrawal

### [Gated DeltaNet-2: Decoupling Erase and Write in Linear Attention](https://arxiv.org/abs/2605.22791)
05/21/26 -- Ali Hatamizadeh, Yejin Choi, Jan Kautz

### [A Bitter Lesson for Data Filtering](https://arxiv.org/abs/2605.19407)
05/19/26 -- Christopher Mohri, John Duchi, Tatsunori Hashimoto

From [Rosinality](<https://x.com/rosinality/status/2057012296178688131>): Larger models need less filtering. This study is mostly based on a small dataset with heuristic filters, but the need for less filtering itself is repeatedly suggested.

### [Forecasting Downstream Performance of LLMs With Proxy Metrics](https://arxiv.org/abs/2605.18607)
05/18/26 -- Arkil Patel, Siva Reddy, Marius Mosbach, Dzmitry Bahdanau

They compute PPL over an “expert trajectory” solution to the question. Then they compute many different metrics (e.g. top-5 token prob, etc.) to find ones that correlate best with downstream perf. The recommendation is not a single metric, but arbitrary metrics specific to each task. Empirical results use DataDecide models.

### [Generalization Dynamics of LM Pre-training](https://jiaxin-wen.github.io/blog/generalization-dynamics)
05/18/26 -- Jiaxin Wen, Zhengxuan Wu, Dawn Song, Lijie Chen

### [Introducing Composer 2.5](https://cursor.com/blog/composer-2-5)
05/18/26 -- Cursor

### [General Preference Reinforcement Learning](https://arxiv.org/abs/2605.18721)
05/18/26 -- Muhammad Umer, Muhammad Ahmed Mohsin, Ahsan Bilal, Arslan Chaudhry, Andreas Haupt, Sanmi Koyejo, Emily Fox, John M. Cioffi

Reconciles RLHF and RLVR into a single method, GRRL, which allows for optimizing multiple dimensions of quality simultaneously.

### [ScheduleFree+: Scaling Learning-Rate-Free & Schedule-Free Learning to Large Language Models](https://arxiv.org/abs/2605.19095)
05/18/26 -- Aaron Defazio

### [Random steps vs. grad steps on CIFAR-10](https://x.com/yule_gan/status/2055311750543675889)
05/15/26 -- Yulu Gan

### [Magnifica Humanitas: On Safeguarding the Human Person in the Time of Artificial Intelligence](https://www.vatican.va/content/leo-xiv/en/encyclicals/documents/20260515-magnifica-humanitas.html)
05/15/26 -- Pope Leo XIV

### [The Efficiency Gap in Byte Modeling](https://arxiv.org/abs/2605.12928)
05/13/26 -- Celine Lee, Jing Nathan Yan, Chen Liang, Jiaxin Shi, Yin Zhang, Jeremiah Liu, Pengcheng Yin, Fernando Pereira, Ed Chi, Derek Cheng, Alexander M. Rush, Ruoxi Wang

Compared byte-level models using autoregressive generation vs diffusion. Diffusion had a huge penalty b/c it couldn't rediscover subword pieces like AR could.

### [20/20 Vision Language Models: A Prescription for Better VLMs through Data Curation Alone](https://arxiv.org/abs/2605.11405)
05/12/26 -- DatologyAI, Siddharth Joshi, Haoli Yin, Rishabh Adiga, Haakon Mongstad, Alvin Deng, Aldo Carranza, Alex Fang, Amro Abbas, Anshuman Suri, Brett Larsen, Daniel Zayas, Darren Teh, David Schwab, Diego Kiner, Fan Pan, Jack Urbanek, Jason Lee, Jason Telanoff, Josh Wills, Kaleigh Mentzer, Luke Merrick, Maximilian Böther, Parth Doshi, Paul Burstein, Pratyush Maini, Ties Robroek, Tony Jiang, Vidhi Jain, Vineeth Dorna, Zhengping Wang, Bogdan Gaza, Ari Morcos, Matthew Leavitt

Datology VLMs. SOTA on the perf/compute tradeoff frontier.

### [Interaction Models: A Scalable Approach to Human-AI Collaboration](https://thinkingmachines.ai/blog/interaction-models/)
05/11/26 -- Thinking Machines Lab

Real-time vision/speech/text models. Emphasis on “collaborative”, so it can interrupt a user, speak over a user, etc. 

There’s a two model system: An <u>interaction model</u> which is real-time, and a <u>background model</u> which does browsing/tool calls/etc. and syncs with the interaction model. Generates in **micro-turns of 200ms interleaved text/image/audio IO**. The 200ms chunks are important because it matches the speed that humans process input. 

**No pretrained (Whisper-like) encoder**. They take in audio sequences directly using dMel ([dMel: Speech Tokenization made Simple](https://arxiv.org/abs/2407.15835)) and images with hMLP ([Three things everyone should know about Vision Transformers](https://arxiv.org/abs/2203.09795)) and use a flow head for the audio decoder ([Flow Matching for Generative Modeling](https://arxiv.org/abs/2210.02747)). The video/audio encoders and audio decoder are trained from-scratch with the LM.

They use a streaming session with 200ms chunked requests. These requests need to be cached, so they had to open an SGLang PR to do so. They also needed some kernel tricks (grouped gemm → gather+gemv). Citations: [Better MoE model inference with warp decode](https://cursor.com/blog/warp-decode) and [Supporting Mixtral in gpt-fast through torch.compile [short]](https://www.thonking.ai/p/short-supporting-mixtral-in-gpt-fast).

Little detail on data and validation sets. Great opportunities for eval!

> We are launching a research grant to encourage more research into the field of interaction models and human-AI collaboration, including but not limited to new frameworks for assessing interactivity quality, with details coming soon.

### [The Truth Lies Somewhere in the Middle (of the Generated Tokens)](https://arxiv.org/abs/2605.09969)
05/11/26 -- Sophie L. Wang, Phillip Isola, Brian Cheung

### [ExploitGym: Can AI Agents Turn Security Vulnerabilities into Real Attacks?](https://arxiv.org/abs/2605.11086)
05/11/26 -- Zhun Wang, Nico Schiller, Hongwei Li, Srijiith Sesha Narayana, Milad Nasr, Nicholas Carlini, Xiangyu Qi, Eric Wallace, Elie Bursztein, Luca Invernizzi, Kurt Thomas, Yan Shoshitaishvili, Wenbo Guo, Jingxuan He, Thorsten Holz, Dawn Song

Became the benchmark that caused the HuggingFace security incidents during the summer (see [Eric Wallace talk](https://www.youtube.com/live/87DyyMV0kCY))

### [BenchCAD: A Comprehensive, Industry-Standard Benchmark for Programmatic CAD](https://arxiv.org/abs/2605.10865)
05/11/26 -- Haozhe Zhang, Kaichen Liu, Miaomiao Chen, Lei Li, Shaojie Yang, Cheng Peng, Hanjie Chen

### [ELF: Embedded Language Flows](https://arxiv.org/abs/2605.10938)
05/11/26 -- Keya Hu, Linlu Qiu, Yiyang Lu, Hanhong Zhao, Tianhong Li, Yoon Kim, Jacob Andreas, Kaiming He

### [Scaling Laws That Extrapolate 300× past the Fit](https://openathena.ai/blog/delphi/)
05/11/26 -- Will Held

### [Soohak: A Mathematician-Curated Benchmark for Evaluating Research-level Math Capabilities of LLMs](https://arxiv.org/abs/2605.09063)
05/09/26 -- Guijin Son, Seungone Kim, Catherine Arnett, Hyunwoo Ko, Hyein Lee, Hyeonah Kang, Jiang Longxi, Jin Yun, JungYup Lee, Kyungmin Lee, Sam Yoosuk Kim, Sang Park, Seunghyeok Hong, SeungJae Lee, Seungyeop Yi, Shinae Shin, SunHye Bok, Sunyoung Shin, Yonghoon Ji, Youngtaek Kim, Hanearl Jung, Akari Asai, Graham Neubig, Sean Welleck, Youngjae Yu, Akshelin R, Alexander B. Ivanov, Boboev Muhammadjon, Chae Young Han, Christian Stump, Cooper R. Anderson, Dmitrii Karp, Dohyun Kwon, Dongryung Yi, DoYong Kwon, Duk-Soon Oh, Eunho Choi, Giovanni Resta, Greta Panova, Huiyun Noh, Hyungryul Baik, Hyungsun Bae, Inomov Mashrafdzhon, Jeewon Kim, Jeong-Rae Kim, Ji Eun Lee, Jiaqi Liu, Jieui Kang, Jimin Kim, Jon-Lark Kim, Joonyeong Won, Junseo Yoon, Junwoo Jo, Kibeom Kim, Kiwoon Kwon, Mario Kummer, Max Mercer, Min Hoon Kim, Minjun Kim, Nahyun Lee, Ng Ze-An, Nicolas Libedinsky, Rafał Marcin Łochowski, Raphaël Lachièze-Rey, Robert Auffarth, Ruichen Zhang, Sejin Park, Seonguk Seo, Shin Jaehoon, Sunatullo, Taewoong Eom, Yeachan Park, Yongseok Jang, Youchan Oh, Zhaoyang Wang, Zoltán Kovács

A nice benchmark for math research!

### [EMO: Pretraining Mixture of Experts for Emergent Modularity](https://arxiv.org/abs/2605.06663)
05/07/26 -- Ryan Wang, Akshita Bhagia, Sewon Min

Document-level router for MoEs to induce domain-specific experts: Restrict all tokens in a document to use a small pool of experts. E.g. a 7B A1B model may have 128 experts with 8 active per tok. EMO restricts the tokens in the document to only pick 8 from only 32 of the 128. This is implemented with a “document router” which calculates an average across all tokens within a document (so we don’t label documents like “math”, but the average score of math documents is probably going to be the same)

Headline result: each expert has “basic capabilities” - so you can prune from 128 → 16 experts and retrain most of the performance of the network (MMLU 39 → 37). That’s 1.74B params. Their baselines show this is similar to if you trained a dense model with the same compute budget.

### [On Training in Imagination](https://arxiv.org/abs/2605.06732)
05/07/26 -- Nadav Timor, Ravid Shwartz-Ziv, Micah Goldblum, Yann LeCun, David Harel

### [New directions in synthetic data](https://www.youtube.com/watch?v=iplAT2pVtgM)
05/07/26 -- Tatsunori Hashimoto

### [Natural Language Autoencoders: Turning Claude’s thoughts into text](https://transformer-circuits.pub/2026/nla/index.html)
05/07/26 -- Anthropic

### [Diversity as the bottleneck in Self-Play](https://ivison.id.au/2026/05/06/self-play.html)
05/06/26 -- Hamish Ivison

RLVR on self-generated problems (self-play) improve LiveCodeBench scores a bit, but then inevitably leads to collapse. Methods for injecting diversity (e.g. batch-level diversity reward) don’t work that well. Blog post calls for better ways of enforcing exploration, and pitches it as an open problem. Built on [Absolute Zero](https://arxiv.org/abs/2505.03335)

### [Terminal-Bench 2.1](https://www.tbench.ai/news/terminal-bench-2-1)
05/06/26 -- The Terminal-Bench Team, Kelly Buchanan

### [Introducing Harvey’s Legal Agent Benchmark](https://www.harvey.ai/blog/introducing-harveys-legal-agent-benchmark)
05/06/26 -- Niko Grupen, Gabe Pereyra, Julio Pereyra

### [ProgramBench: Can Language Models Rebuild Programs From Scratch?](https://arxiv.org/abs/2605.03546)
05/05/26 -- John Yang, Kilian Lieret, Jeffrey Ma, Parth Thakkar, Dmitrii Pedchenko, Sten Sootla, Emily McMilin, Pengcheng Yin, Rui Hou, Gabriel Synnaeve, Diyi Yang, Ofir Press

### [VideoNet: A Large-Scale Dataset for Domain-Specific Action Recognition](https://arxiv.org/abs/2605.02834)
05/04/26 -- Tanush Yadav, Mohammadreza Salehi, Jae Sung Park, Vivek Ramanujan, Hannaneh Hajishirzi, Yejin Choi, Ali Farhadi, Rohun Tripathi, Ranjay Krishna

Big action QA dataset of 1000 examples (things like “what type of spin is this ballerina doing”) in 37 domains (things like “crochet”). Additional 500K (16K clips) open dataset of train data which bumps Molmo2 4B to SOTA. They argue its an up-to-date action QA benchmark for VLAs. Data collected by throwing money at Prolific annotators. Open model SOTA is 55%, closed models at 70%.

### [MolmoAct2: Action Reasoning Models for Real-World Deployment](https://arxiv.org/abs/2605.02881)
05/04/26 -- Haoquan Fang, Jiafei Duan, Donovan Clay, Sam Wang, Shuo Liu, Weikai Huang, Xiang Fan, Wei-Chuan Tsai, Shirui Chen, Yi Ru Wang, Shanli Xing, Jaemin Cho, Jae Sung Park, Ainaz Eftekhar, Peter Sushko, Karen Farley, Angad Wadhwa, Cole Harrison, Winson Han, Ying-Chun Lee, Eli VanderBilt, Rose Hendrix, Suveen Ellawela, Lucas Ngoo, Joyce Chai, Zhongzheng Ren, Ali Farhadi, Dieter Fox, Ranjay Krishna

### [Compute Optimal Tokenization](https://arxiv.org/abs/2605.01188)
05/02/26 -- Tomasz Limisiewicz, Artidoro Pagnoni, Srini Iyer, Mike Lewis, Sachin Mehta, Alisa Liu, Margaret Li, Gargi Ghosh, Luke Zettlemoyer

Scaling laws for optimal compression rate.

You can compute scaling laws that change the tokenizer at larger scales → simply fit your scaling laws to {# params, # bytes} instead of {# params, # toks}. Scaling laws give optimal compression rates. The <u>optimal compression rate slightly decreased at scale (4 → 3 bytes/tok at the scales they tested)</u>. The optimal compression rate fit with BLT models holds for BPE and SuperBPE models

Critique:
- Didn’t account for <u>inference time compute / overtraining</u>. We don’t care about compute-optimality now that everything is overtrained.
- Only results on C4 loss. Perhaps loss-optimal model is not downstream-optimal.
- To my understanding, did not make a statement that “bytes or BPE is better”. Just that 3ish bytes/tok is the magic tokenization

### [Proteo-R1: Reasoning Foundation Models for De Novo Protein Design](https://arxiv.org/abs/2605.02937)
05/01/26 -- Fang Wu, Weihao Xuan, Heli Qi, Hanqun Cao, Heng-Jui Chang, Zeqi Zhou, Haokai Zhao, Ma Jian, Carl Ma, Yu-Chi Cheng, Kuan Pang, Xiangru Tang, Zehong Wang, Guanlue Li, Hanchen Wang, Kejun Ying, Pan Lu, Chiho Im, Seungju Han, Peng Xia, Tinson Xu, Yinxi Li, Deyao Zhu, Pheng-Ann Heng, Naoto Yokoya, Masashi Sugiyama, Li Erran Li, Jure Leskovec, Yejin Choi

Protein design models typically zero-shot generate proteins, but we know thinking can help with these kinds of generation tasks. This paper “decouples molecular understanding from geometric generation”. They use a two-model approach, a multimodal LLM attempts to understand the protein, structure, and text description; while a generation expert performs the design. Uses ESM and AlphaFold 3 in-loop

## April

### [How people ask Claude for personal guidance](https://www.anthropic.com/research/claude-personal-guidance)
04/30/26 -- Anthropic

76% of “personal guidance” is {health, career, relationship, finance}. The rest is {personal development (exam prep, goal setting, digital addiction help), spirituality, legal (e.g. real estate and rental dispute), consumer products (rental, vehicle decisions), parenting, travel planning, immigration}

Claude is sycophantic in 9% of conversations, but increases to 25% in relationship and 38% in spirituality. Authors recommend synth data to fix the problem.

### [Accelerating RL Post-Training Rollouts via System-Integrated Speculative Decoding](https://arxiv.org/abs/2604.26779?linkId=100000420267663)
04/29/26 -- Hayate Iso, Tiyasa Mitra, Sudipta Mondal, Rasoul Shafipour, Venmugil Elango, Terry Kong, Yuki Huang, Seonjin Na, Izzy Putterman, Benjamin Chislett, Maor Ashkenazi, Joseph Guman, Gerald Shen, Tugrul Konuk, Ashwath Aithal, Ritika Borkar, Ran Zilberstein, Bita Rouhani

Speculative decoding for RL. Engineering tech report about combining MTP heads, speculative decoding and async RL to get a 2.5x training speedup for a 235B model

### [Multi-Teacher On-Policy Distillation: A New Post-Training Primitive](https://yumoxu.notion.site/multi-teacher-on-policy-distillation#34e817121112805b92a5d638e116f45c)
04/29/26 -- Yumo Xu

### [Subliminal Steering: Stronger Encoding of Hidden Signals](https://arxiv.org/abs/2604.25783)
04/28/26 -- George Morgulis, John Hewitt

- Subliminal learning is where a student model inherits an innocuous bias from a teacher model (e.g. training on ChatGPT traces and your Llama fine-tune suddenly keeps using uses “delve”). See [Synthetic Data for any Differentiable Target](https://arxiv.org/abs/2604.08423) for more creative examples
- This has been shown in the past with a prompt (”mix in delve when you answer this question”).
- The authors show you can inject this subliminal bias this with a <u>steering vector</u>. They find the steering vector by <u>training the model with a single unfrozen vector attached to one of the outputs of the MLP</u>.
- This trained vector is their “steering vector” (they don’t find it using SAEs or any mech-interpy stuff).
- Opinion:
    - Method is neat. Execution is not as good as [Synthetic Data for any Differentiable Target](https://arxiv.org/abs/2604.08423). Obviously cleaner than prompting, but prompting *is simpler and does work*.
    - Would’ve been nice to see more complicated behavior than multi-word phrases.

### [DeepSeek V4's Secret: 98% Less Memory](https://www.youtube.com/watch?v=q8holiIirgo)
04/28/26 -- Jia-Bin Huang

### [Introducing talkie: a 13B vintage language model from 1930](https://talkie-lm.com/introducing-talkie)
04/27/26 -- Nick Levine, David Duvenaud, Alec Radford

Model trained with open data up to a 1930 cutoff date. Uses OCR-ed data from Internet Archive and Common Pile. Trained a 13B-1xC model. Post-training was done by curating high-quality old texts (etiquette manuals, “knowledge books”, parlor guides) and generating synth post-training data (ask Claude to convert to summarization, QA and multi-turn tasks).

OCR was not perfect. Using human-rewrites made training 3x faster, using a regex cleaner led to 2x faster, suggesting OCR would lead to headroom in training performance. Also, there were some data leaks (data written after 1930). Non-trivial pass@100 HumanEval scores (so, it can learn purely from ICL with, in theory, no Python in its training data)

### [Nemotron 3 Nano Omni: Efficient and Open Multimodal Intelligence](https://arxiv.org/abs/2604.24954)
04/27/26 -- NVIDIA, Amala Sanjay Deshmukh, Kateryna Chumachenko, Tuomas Rintamaki, Matthieu Le, Tyler Poon, Danial Mohseni Taheri, Ilia Karmanov, Guilin Liu, Jarno Seppanen, Arushi Goel, Mike Ranzinger, Greg Heinrich, Guo Chen, Lukas Voegtle, Philipp Fischer, Timo Roman, Karan Sapra, Collin McCarthy, Shaokun Zhang, Fuxiao Liu, Hanrong Ye, Yi Dong, Mingjie Liu, Yifan Peng, Piotr Zelasko, Zhehuai Chen, Nithin Rao Koluguri, Nune Tadevosyan, Lilit Grigoryan, Ehsan Hosseini Asl, Pritam Biswas, Leili Tavabi, Yuanhang Su, Zhiding Yu, Peter Jin, Alexandre Milesi, Netanel Haber, Yao Xu, Sarah Amiraslani, Nabin Mulepati, Eric Tramel, Jaehun Jung, Ximing Lu, Brandon Cui, Jin Xu, Zhiqi Li, Shihao Wang, Yuanguo Kuang, Huck Yang, Boyi Li, Hongxu Yin, Song Han, Bilal Kartal, Pavlo Molchanov, Adi Renduchintala, Charles Wang, David Mosallanezhad, Soumye Singhal, Luis Vega, Katherine Cheung, Sreyan Ghosh, Yian Zhang, Alexander Bukharin, Venkat Srinivasan, Johnny Greco, Andre Manoel, Maarten Van Segbroeck, Suseella Panguliri, Rohit Watve, Divyanshu Kakwani, Shubham Pachori, Jeffrey Glick, Radha Sri-Tharan, Aileen Zaman, Khanh Nguyen, Shi Chen, Jiaheng Fang, Qing Miao, Wenfei Zhou, Yu Wang, Zaid Pervaiz Bhat, Varun Praveen, Arihant Jain, Ramanathan Arunachalam, Tomasz Kornuta, Ashton Sharabiani, Amy Shen, Wei Huang, Yi-Fu Wu, Ali Roshan Ghias, Huiying Li, Brian Yu, Nima Tajbakhsh, Chen Cui, Wenwen Gao, Li Ding, Terry Kong, Manoj Kilaru, Anahita Bhiwandiwalla, Marek Wawrzos, Daniel Korzekwa, Pablo Ribalta, Grzegorz Chlebus, Besmira Nushi, Ewa Dobrowolska, Maciej Jakub Mikulski, Kunal Dhawan, Steve Huang, Jagadeesh Balam, Yongqiang Wang, Nikolay Karpov, Valentin Mendelev, George Zelenfroynd, Meline Mkrtchyan, Omri Almog, Bhavesh Pawar, Rameshwar Shivbhakta, Sudeep Sabnis, Ashrton Sharabiani, Negar Habibi, Geethapriya Venkataramani, Pamela Peng, Prerit Rodney, Serge Panev, Richard Mazzarese, Nicky Liu, Michael Fukuyama, Andrii Skliar, Roger Waleffe, Duncan Riach, Yunheng Zou, Jian Hu, Hao Zhang, Binfeng Xu, Yuhao Yang, Zuhair Ahmed, Carlo del Mundo, Chad Voegele, Zhiyu Cheng, Nave Assaf, Daniel Afrimi, Natan Bagrov, Ran Zilberstein, Ofri Masad, Eugene Khvedchenia, Borys Tymchenko, Tomer Asida, Parth Mannan, Victor Cui, Michael Evans, Katherine Luna, Jie Lou, Pinky Xu, Guyue Huang, Michael Boone, Pradeep Thalasta, Adeola Adesoba, Dina Yared, Christopher Parisien, Leon Derczynski, Shaona Ghosh, Wes Feely, Micah Schaffer, Barnaby Simkin, Tomasz Grzegorzek, Rishabh Garg, Aastha Jhunjhunwala, Sergei Kolchenko, Farzan Memarian, Haran Kumar, Shiv Kumar, Isabel Hulseman, Anjali Shah, Kari Briski, Padmavathy Subramanian, Joey Conway, Udi Karpas, Jane Polak Scowcroft, Annie Surla, Shilpa Ammireddy, Ellie Evans, Jesse Oliver, Tom Balough, Chia-Chih Chen, Sandip Bhaskar, Alejandra Rico, Bardiya Sadeghi, Seph Mard, Meredith Price, Laya Sleiman, Saori Kaji, Wesley Helmholz, Wendy Quan, Michael Lightstone, Jonathan Cohen, Jian Zhang, Oleksii Kuchaiev, Boris Ginsburg, Jan Kautz, Eileen Long, Mohammad Shoeybi, Mostofa Patwary, Oluwatobi Olabiyi, Andrew Tao, Bryan Catanzaro

Nice omni model data details. However, video / audio data is not public

### [DeepSeek-V4: Towards Highly Efficient Million-Token Context Intelligence](https://arxiv.org/abs/2606.19348)
04/26/26 -- DeepSeek-AI, Anyi Xu, Bangcai Lin, Bing Xue, Bingxuan Wang, Bingzheng Xu, Bochao Wu, Bowei Zhang, Chaofan Lin, Chen Dong, Chenchen Ling, Chengda Lu, Chenggang Zhao, Chengqi Deng, Chengyu Hou, Chenhao Xu, Chenze Shao, Chong Ruan, Conner Sun, Damai Dai, Daya Guo, Dejian Yang, Deli Chen, Donghao Li, Dongjie Ji, Erhang Li, Fang Wei, Fangyun Lin, Fangzhou Yuan, Feiyu Xia, Fucong Dai, Guangbo Hao, Guanting Chen, Guoai Cao, Guolai Meng, Guowei Li, Han Yu, Han Zhang, Hanwei Xu, Hao Li, Haofen Liang, Haoling Zhang, Haoming Luo, Haoran Wei, Haotian Yuan, Haowei Zhang, Haowen Luo, Haoyu Chen, Haozhe Ji, Hengqing Zhang, Honghui Ding, Hongxuan Tang, Huanqi Cao, Huazuo Gao, Hui Qu, Hui Zeng, J Yang, JQ Zhu, Jia Luo, Jia Song, Jia Yu, Jialiang Huang, Jialu Cai, Jian Liang, Jiangting Zhou, Jiasheng Ye, Jiashi Li, Jiaxin Xu, Jiewen Hu, Jieyu Yang, Jin Chen, Jin Yan, Jingchang Chen, Jingli Zhou, Jingting Xiang, Jingyang Yuan, Jingyuan Cheng, Jingzi Zhou, Jinhua Zhu, Jiping Yu, Joseph Sun, Jun Ran, Junguang Jiang, Junjie Qiu, Junlong Li, Junmin Zheng, Junxiao Song, Kai Dong, Kaige Gao, Kang Guan, Kexing Zhou, Kezhao Huang, Kuai Yu, Lean Wang, Lecong Zhang, Lei Wang, Leyi Xia, Li Zhang, Liang Zhao, Lihua Guo, Lingxiao Luo, Linwang Ma, Linyan Zhu, Litong Wang, Liyu Cai, Liyue Zhang, Longhao Chen, MS Di, MY Xu, Max Mei, Miaojun Wang, Mingchuan Zhang, Minghua Zhang, Minghui Tang, Mingming Li, Mingxu Zhou, Minmin Han, Ning Wang, Panpan Huang, Panpan Wang, Peixin Cong, Peiyi Wang, Peng Zhang, Qiancheng Wang, Qihao Zhu, Qingyang Li, Qinyu Chen, Qiushi Du, Qiwei Jiang, Rui Tian, Ruifan Xu, Ruijie Lu, Ruiling Xu, Ruiqi Ge, Ruisong Zhang, Ruizhe Pan, Runji Wang, Runqian Chen, Runqiu Yin, Runxin Xu, Ruomeng Shen, Ruoyu Zhang, Ruyi Chen, SH Liu, Shanghao Lu, Shangmian Sun, Shangyan Zhou, Shanhuang Chen, Shaofei Cai, Shaoheng Nie, Shaoqing Wu, Shaoyuan Chen, Shengding Hu, Shengyu Liu, Shiqiang Hu, Shirong Ma, Shiyu Wang, Shuiping Yu, Shunfeng Zhou, Shuting Pan, Shuying Yu, Songyang Zhou, Tao Ni, Tao Yun, Tian Jin, Tian Pei, Tian Ye, Tianle Lin, Tianran Ji, Tianyi Cui, Tianyuan Yue, Tingting Yu, Tun Wang, W Zhang, WL Xiao, Wangding Zeng, Wei An, Weilin Zhao, Wen Liu, Wenfeng Liang, Wenjie Pang, Wenjing Luo, Wenjing Yao, Wenjun Gao, Wenkai Yang, Wenlve Huang, Wenqing Hou, Wentao Zhang, Wenting Ma, Xi Gao, Xiang He, Xiangwen Wang, Xianzu Wang, Xiao Bi, Xiaodong Liu, Xiaohan Wang, Xiaokang Chen, Xiaokang Zhang, Xiaotao Nie, Xiaowen Sun, Xiaoxiang Wang, Xin Cheng, Xin Liu, Xin Xie, Xingchao Liu, Xingchen Liu, Xingkai Yu, Xingyou Li, Xinyu Yang, Xinyu Zhang, Xu Chen, Xuanyu Wang, Xuecheng Su, Xueyin Chen, Xuheng Lin, Xuwei Fu, YC Yan, YQ Wang, YW Ma, Yanfeng Luo, Yang Zhang, Yanhong Xu, Yanru Ma, Yanwen Huang, Yao Li, Yao Xu, Yao Zhao, Yaofeng Sun, Yaohui Wang, Yi Qian, Yi Shao, Yi Yu, Yichao Zhang, Yifan Ding, Yifan Shi, Yijia Wu, Yiliang Xiong, Yiling Ma, Ying He, Ying Tang, Ying Zhou, Yingjia Luo, Yinmin Zhong, Yishi Piao, Yisong Wang, Yixiang Zhang, Yixiao Chen, Yixuan Tan, Yixuan Wei, Yiyang Ma, Yiyuan Liu, Yonglun Yang, Yongqiang Guo, Yongtong Wu, Yu Wu, YuKun Li, Yuan Cheng, Yuan Ou, Yuanfan Xu, Yuanhao Li, Yuduan Wang, Yuehan Yang, Yuer Xu, Yuhan Wu, Yuhao Meng, Yuheng Zou, Yukun Zha, Yunfan Xiong, Yupeng Chen, Yuping Lin, Yuqian Cao, Yuqian Wang, Yushun Zhang, Yuting Yan, Yutong Lin, Yuxian Gu, Yuxiang Luo, Yuxiang You, Yuxuan Liu, Yuxuan Zhou, Yuyang Zhou, Yuzhen Huang, ZF Wu, Zehao Wang, Zehua Zhao, Zehui Ren, Zekai Zhang, Zhangli Sha, Zhe Fu, Zhe Ju, Zhean Xu, Zhenda Xie, Zhengyan Zhang, Zheren Gao, Zhewen Hao, Zhibin Gou, Zhicheng Ma, Zhigang Yan, Zhihong Shao, Zhixian Huang, Zhixuan Chen, Zhiyu Wu, Zhizhou Ren, Zhongyu Wu, Zhuoshu Li, Zhuping Zhang, Zian Xu, Zihao Wang, Zihua Qu, Zihui Gu, Zijia Zhu, Zilin Li, Zipeng Zhang, Ziwei Xie, Ziyi Gao, Ziyi Wan, Zizheng Pan, Zongqing Yao

### [Scaling Self-Play with Self-Guidance](https://arxiv.org/abs/2604.20209)
04/22/26 -- Luke Bailey, Kaiyue Wen, Kefan Dong, Tatsunori Hashimoto, Tengyu Ma

Self play should improve forever (in theory): there’s a conjecturer and a solver, and they can continuously learn from each other. In practice, the conjecturer can learn to generate artificially complex problems, where the solver cannot learn.

Self-Guided Self-Play (SGS) → A self-play algorithm where <u>the language model guides the Conjecturer away from degeneracy.</u> This is done with a {Solver, Conjecture, Guide}, where the guide scores problems’ relevance to unknown problems. The {solver, conjecturer} are trained (two separate models, same base), the {guide} is not.

Solver is trained on REINFORCE with binary reward (”REINFORCE1/2”). Conjecturer is trained with REINFORCE using $R_\text{synth}=R_\text{solve}\cdot R_\text{guide}$ where the “solve reward” is how hard the problem is $R_\text{solve}=1-s(\bar{x})$ and $R_\text{guide}=\rho(x,\bar{x})$ is estimating the similarity to the target theorem $\bar{x}$

On Lean theorem proving, SGS outperforms RL baselines. They train a 7B model with 200 rounds of self play to beat a 671B model’s pass@4.

### [SWE-chat: Coding Agent Interactions From Real Users in the Wild](https://arxiv.org/abs/2604.20779)
04/22/26 -- Joachim Baumann, Vishakh Padmakumar, Xiang Li, John Yang, Diyi Yang, Sanmi Koyejo

### [Train Separately, Merge Together: Modular Post-Training with Mixture-of-Experts](https://allenai.org/papers/bar)
04/20/26 -- Jacob Morrison, Sanjay Adhikesaven, Akshita Bhagia, Matei Zaharia, Noah A. Smith, Sewon Min

Introduce BAR (Branch-Adapt-Route) a FlexOlmo-style training setup for “post-training” (midtrain, SFT, RL). Unlike FlexOlmo, which trains full-private FFNs (with frozen shared params), they train N models where *everything is unfrozen*. Then, the merge the weights of the shared params (attention, layer norm, embeddings) and keep the private FFNs (so, it’s semi-private). Allows for *adding FFNs*. So, if you want a new capability, instead of adding it to a pool and performing all of mid-and-post-training again, you can add an expert to the final checkpoint with the same procedure.

Empirical results are good. Stronger than BTX (a fully-private baseline), while having a similar (slightly higher) cost.

### [Neural Garbage Collection: Learning to Forget while Learning to Reason](https://arxiv.org/abs/2604.18002)
04/20/26 -- Michael Y. Li, Jubayer Ibn Hamid, Emily B. Fox, Noah D. Goodman

A model that learns to throw away KV cache entries while it’s generating a rollout. Learns only from outcome-based reward.

We can think of this as calculating “scores” for each KV entry (using the average attention scores for the last $w=5$ queries; i.e. the most recent 5 generated toks), aggregates into blocks (of 32 tokens) and throws away the lowest scoring blocks. Intuitively, this would correspond to chunks of the rollout which are no longer useful for the model to reference.

Works way better than baseline methods (StreamingLLM, SnapKV). Supports Roughly a 2-3x compression before significant performance degration.

### [Qwen3.5-Omni Technical Report](https://arxiv.org/abs/2604.15804)
04/17/26 -- Qwen Team

Higher seq len, natively multimodal. Iteratively better architecture. **Up to 10K hours of audio, and a new interleaved talker architecture (not dual-track like Qwen 3 Omni)**. This is a simpler setup - it simply generates autoregressively and switches between text and audio tokens.

### [π0.7: a Steerable Generalist Robotic Foundation Model with Emergent Capabilities](https://arxiv.org/abs/2604.15483)
04/16/26 -- Physical Intelligence, Bo Ai, Ali Amin, Raichelle Aniceto, Ashwin Balakrishna, Greg Balke, Kevin Black, George Bokinsky, Shihao Cao, Thomas Charbonnier, Vedant Choudhary, Foster Collins, Ken Conley, Grace Connors, James Darpinian, Karan Dhabalia, Maitrayee Dhaka, Jared DiCarlo, Danny Driess, Michael Equi, Adnan Esmail, Yunhao Fang, Chelsea Finn, Catherine Glossop, Thomas Godden, Ivan Goryachev, Lachlan Groom, Haroun Habeeb, Hunter Hancock, Karol Hausman, Gashon Hussein, Victor Hwang, Brian Ichter, Connor Jacobsen, Szymon Jakubczak, Rowan Jen, Tim Jones, Gregg Kammerer, Ben Katz, Liyiming Ke, Mairbek Khadikov, Chandra Kuchi, Marinda Lamb, Devin LeBlanc, Brendon LeCount, Sergey Levine, Xinyu Li, Adrian Li-Bell, Vladislav Lialin, Zhonglin Liang, Wallace Lim, Yao Lu, Enyu Luo, Vishnu Mano, Nandan Marwaha, Aikys Mongush, Liam Murphy, Suraj Nair, Tyler Patterson, Karl Pertsch, Allen Z. Ren, Gavin Schelske, Charvi Sharma, Baifeng Shi, Lucy Xiaoyang Shi, Laura Smith, Jost Tobias Springenberg, Kyle Stachowicz, Will Stoeckle, Jiaming Tang, Jimmy Tanner, Shalom Tekeste, Marcel Torne, Kyle Vedder, Quan Vuong, Anna Walling, Haohuan Wang, Jason Wang, XuDong Wang, Chris Whalen, Samuel Whitmore, Blake Williams, Charles Xu, Sukwon Yoo, Lili Yu, Wuming Zhang, Zhuoyang Zhang, Ury Zhilinsky

### [Seedance 2.0: Advancing Video Generation for World Complexity](https://arxiv.org/abs/2604.14148)
04/15/26 -- Team Seedance, De Chen, Liyang Chen, Xin Chen, Ying Chen, Zhuo Chen, Zhuowei Chen, Feng Cheng, Tianheng Cheng, Yufeng Cheng, Mojie Chi, Xuyan Chi, Jian Cong, Qinpeng Cui, Fei Ding, Qide Dong, Yujiao Du, Haojie Duanmu, Junliang Fan, Jiarui Fang, Jing Fang, Zetao Fang, Chengjian Feng, Yu Gao, Diandian Gu, Dong Guo, Hanzhong Guo, Qiushan Guo, Boyang Hao, Hongxiang Hao, Haoxun He, Jiaao He, Qian He, Tuyen Hoang, Heng Hu, Ruoqing Hu, Yuxiang Hu, Jiancheng Huang, Weilin Huang, Zhaoyang Huang, Zhongyi Huang, Jishuo Jin, Ming Jing, Ashley Kim, Shanshan Lao, Yichong Leng, Bingchuan Li, Gen Li, Haifeng Li, Huixia Li, Jiashi Li, Ming Li, Xiaojie Li, Xingxing Li, Yameng Li, Yiying Li, Yu Li, Yueyan Li, Chao Liang, Han Liang, Jianzhong Liang, Ying Liang, Wang Liao, J. H. Lien, Shanchuan Lin, Xi Lin, Feng Ling, Yue Ling, Fangfang Liu, Jiawei Liu, Jihao Liu, Jingtuo Liu, Shu Liu, Sichao Liu, Wei Liu, Xue Liu, Zuxi Liu, Ruijie Lu, Lecheng Lyu, Jingting Ma, Tianxiang Ma, Xiaonan Nie, Jingzhe Ning, Junjie Pan, Xitong Pan, Ronggui Peng, Xueqiong Qu, Yuxi Ren, Yuchen Shen, Guang Shi, Lei Shi, Yinglong Song, Fan Sun, Li Sun, Renfei Sun, Wenjing Tang, Boyang Tao, Zirui Tao, Dongliang Wang, Feng Wang, Hulin Wang, Ke Wang, Qingyi Wang, Rui Wang, Shuai Wang, Shulei Wang, Weichen Wang, Xuanda Wang, Yanhui Wang, Yue Wang, Yuping Wang, Yuxuan Wang, Zijie Wang, Ziyu Wang, Guoqiang Wei, Meng Wei, Di Wu, Guohong Wu, Hanjie Wu, Huachao Wu, Jian Wu, Jie Wu, Ruolan Wu, Shaojin Wu, Xiaohu Wu, Xinglong Wu, Yonghui Wu, Ruiqi Xia, Xin Xia, Xuefeng Xiao, Shuang Xu, Bangbang Yang, Jiaqi Yang, Runkai Yang, Tao Yang, Yihang Yang, Zhixian Yang, Ziyan Yang, Fulong Ye, Bingqian Yi, Xing Yin, Yongbin You, Linxiao Yuan, Weihong Zeng, Xuejiao Zeng, Yan Zeng, Siyu Zhai, Zhonghua Zhai, Bowen Zhang, Chenlin Zhang, Heng Zhang, Jun Zhang, Manlin Zhang, Peiyuan Zhang, Shuo Zhang, Xiaohe Zhang, Xiaoying Zhang, Xinyan Zhang, Xinyi Zhang, Yichi Zhang, Zixiang Zhang, Haiyu Zhao, Huating Zhao, Liming Zhao, Yian Zhao, Guangcong Zheng, Jianbin Zheng, Xiaozheng Zheng, Zerong Zheng, Kuan Zhu, Feilong Zuo

### [How Can We Synthesize High-Quality Pretraining Data? A Systematic Study of Prompt Design, Generator Model, and Source Data](https://arxiv.org/abs/2604.13977)
04/15/26 -- Joel Niklaus, Atsuki Yamaguchi, Michal Štefánik, Guilherme Penedo, Hynek Kydlíček, Elie Bakouch, Lewis Tunstall, Edward Emanuel Beeching, Thibaud Frere, Colin Raffel, Leandro von Werra, Thomas Wolf

### [Nemotron 3 Super: Open, Efficient Mixture-of-Experts Hybrid Mamba-Transformer Model for Agentic Reasoning](https://research.nvidia.com/labs/nemotron/files/NVIDIA-Nemotron-3-Super-Technical-Report.pdf)
04/14/26 -- NVIDIA, Aakshita Chandiramani, Aaron Blakeman, Abdullahi Olaoye, Abhibha Gupta, Abhilash Somasamudramath, Abhinav Khattar, Adeola Adesoba, Adi Renduchintala, Adil Asif, Aditya Agrawal, Aditya Vavre, Ahmad Kiswani, Aishwarya Padmakumar, Ajay Hotchandani, Akanksha Shukla, Akhiad Bercovich, Aleksander Ficek, Aleksandr Shaposhnikov, Alex Gronskiy, Alex Kondratenko, Alex Neefus, Alex Steiner, Alex Yang, Alexander Bukharin, Alexander Young, Ali Hatamizadeh, Ali Taghibakhshi, Alina Galiautdinova, Alisa Liu, Alok Kumar, Ameya Sunil Mahabaleshwarkar, Amir Klein, Amit Zuker, Amnon Geifman, Anahita Bhiwandiwalla, Ananth Subramaniam, Andrew Tao, Anjaney Shrivastava, Anjulie Agrusa, Ankur Srivastava, Ankur Verma, Ann Guan, Anna Shors, Annamalai Chockalingam, Anubhav Mandarwal, Aparnaa Ramani, Arham Mehta, Arti Jain, Arun Venkatesan, Asha Anoosheh, Ashwath Aithal, Ashwin Poojary, Asif Ahamed, Asit Mishra, Asli Sabanci Demiroz, Asma Kuriparambil Thekkumpate, Atefeh Sohrabizadeh, Avinash Kaur, Ayush Dattagupta, Barath Subramaniam Anandan, Bardiya Sadeghi, Barnaby Simkin, Ben Lanir, Benedikt Schifferer, Benjamin Chislett, Besmira Nushi, Bilal Kartal, Bill Thiede, Bita Darvish Rouhani, Bobby Chen, Boris Ginsburg, Brandon Norick, Branislav Kisacanin, Brian Yu, Bryan Catanzaro, Buvaneswari Mani, Carlo del Mundo, Chankyu Lee, Chanran Kim, Chantal Hwang, Chao Ni, Charles Wang, Charlie Truong, Cheng-Ping Hsieh, Chenhan Yu, Chenjie Luo, Cherie Wang, Chetan Mungekar, Chintan Patel, Chris Alexiuk, Chris Holguin, Chris Wing, Christian Munley, Christopher Parisien, Chuck Desai, Chunyang Sheng, Collin Neale, Cyril Meurillon, Dakshi Kumar, Dan Gil, Dan Su, Dane Corneil, Daniel Afrimi, Daniel Burkhardt Eliuth Triana, Daniel Egert, Daniel Fatade, Daniel Lo, Daniel Rohrer, Daniel Serebrenik, Daniil Sorokin, Daria Gitman, Daria Levy, Darko Stosic, David Edelsohn, David Messina, David Mosallanezhad, David Tamok, Deena Donia, Deepak Narayanan, Devin O'Kelly, Dheeraj Peri, Dhruv Nathawani, Di Wu, Dima Rekesh, Dina Yared, Divyanshu Kakwani, Dmitry Konyagin Brandon Tuttle, Dong Ahn, Dongfu Jiang, Dorrin Poorkay, Douglas O'Flaherty, Duncan Riach, Dusan Stosic, Dustin Van Stee, Edgar Minasyan, Edward Lin, Eileen Peters Long, Elad Segal, Elena Lantz, Elena Lewis, Ellie Evans, Elliott Ning, Eric Chung, Eric Harper, Eric Pham-Hung, Eric W. Tramel, Erick Galinkin, Erik Pounds, Esti Etrog, Evan Briones, Evan Wu, Evelina Bakhturina, Evgeny Tsykunov, Ewa Dobrowolska, Farshad Saberi Movahed, Farzan Memarian, Fay Wang, Fei Jia, Felipe Soares, Felipe Vieira Frujeri, Feng Chen, Fengguang Lin, Ferenc Galko, Fortuna Zhang, Frankie Siino, Frida Hou, Gantavya Bhatt, Gargi Prasad, Geethapriya Venkataramani, Geetika Gupta, George Armstrong, Gerald Shen, Giulio Borghesi, Gordana Neskovic, Gorkem Batmaz, Grace Lam, Grace Wu, Greg Pauloski, Greyson Davis, Grigor Nalbandyan, Guoming Zhang, Guy Farber, Guyue Huang, Haifeng Qian, Haran Kumar Shiv Kumar, Harry Kim, Harsh Sharma, Hayate Iso, Hayley Ross, Herbert Hum, Herman Sahota, Hexin Wang, Himanshu Soni, Hiren Upadhyay, Huy Nguyen, Iain Cunningham, Ido Galil, Ido Shahaf, Igino Padovani, Igor Gitman, Igor Shovkun, Ikroop Dhillon, Ilya Loshchilov, Ingrid Kelly, Itamar Schen, Itay Levy, Ivan Moshkov, Izik Golan, Izzy Putterman, Jain Tu, Jan Baczek, Jan Kautz, Jane Polak Scowcroft, Janica Rosenberg, Jared Casper, Jarrod Pflum, Jason Grant, Jason Sewall, Jatin Mitra, Jeffrey Glick, Jenny Chen, Jesse Oliver, Jiacheng Xu, Jiafan Zhu, Jialin Song, Jian Zhang, Jiaqi Zeng, Jie Lou, Jill Milton, Jim Chow, Jimmy Zhang, Jinhang Choi, Jining Huang, Jocelyn Huang, Joel Caruso, Joey Conway, Joey Guman, Johan Jatko, John Kamalu, Johnny Greco, Jonathan Cohen, Jonathan Raiman, Joseph Jennings, Joyjit Daw, Juan Yu, Julio Tapia, Junkeun Yi, Jupinder Parmar, Jyothi Achar, Kari Briski, Kartik Mattoo, Katherine Cheung, Katherine Luna, Keith Wyss, Kevin Shih, Kezhi Kong, Khanh Nguyen, Khushi Bhardwaj, Kirill Buryak, Kirthi Shankar Sivamani, Konstantinos Krommydas, Kris Murphy, Krishna C. Puvvada, Krzysztof Pawelec, Kumar Anik, Laikh Tewari, Laya Sleiman, Leo Du, Leon Derczynski, Li Ding, Lilach Ilan, Lingjie Wu, Lizzie Wei, Luis Vega, Lun Su, Maarten Van Segbroeck, Maer Rodrigues de Melo, Magaret Zhang, Mahan Fathi, Makesh Narsimhan Sreedhar, Makesh Sreedhar, Makesh Tarun Chandran, Manuel Reyes Gomez, Maor Ashkenazi, Marc Cuevas, Marc Romeijn, Margaret Zhang, Mark Cai, Mark Gabel, Markus Kliegl, Martyna Patelka, Maryam Moosaei, Matthew Varacalli, Matvei Novikov, Mauricio Ferrato, Mehrzad Samadi, Melissa Corpuz, Meng Xin, Mengdi Wang, Mengru Wang, Meredith Price, Micah Schaffer, Michael Andersch, Michael Boone, Michael Evans, Michael Z Wang, Miguel Martinez, Mikail Khona, Mike Chrzanowski, Mike Hollinger, Mingyuan Ma, Minseok Lee, Mohammad Dabbah, Mohammad Shoeybi, Mostofa Patwary, Nabin Mulepati, Nader Khalil, Najeeb Nabwani, Nancy Agarwal, Nanthini Balasubramaniam, Narimane Hennouni, Narsi Kodukula, Natalie Hereth, Nathaniel Pinckney, Nave Assaf, Negar Habibi, Nestor Qin, Neta Zmora, Netanel Haber, Nick Reamaroon, Nickson Quak, Nidhi Bhatia, Nikhil Jukar, Nikki Pope, Nikolai Ludwig, Nima Tajbakhsh, Nir Ailon, Nirmal Juluru, Nirmalya De, Nowel Pitt, Oleg Rybakov, Oleksii Hrinchuk, Oleksii Kuchaiev, Olivier Delalleau, Oluwatobi Olabiyi, Omer Ullman Argov, Omri Almog, Omri Puny, Oren Tropp, Otavio Padovani, Ouye Xie, Parth Chadha, Pasha Shamis, Paul Gibbons, Pavlo Molchanov, Peter Belcak, Peter Jin, Pinky Xu, Piotr Januszewski, Pooya Jannaty, Prachi Shevate, Pradeep Thalasta, Pranav Prashant Thombre, Prasoon Varshney, Prerana Gambhir, Pritam Gundecha, Przemek Tredak, Qing Miao, Qiyu Wan, Quan Tran Minh, Rabeeh Karimi Mahabadi, Rachel Oberman, Rachit Garg, Rahul Kandu, Raina Zhong, Ran El-Yaniv, Ran Zilberstein, Rasoul Shafipour, Renee Yao, Renjie Pi, Richard Mazzarese, Richard Wang, Rick Izzo, Ridhima Singla, Rima Shahbazyan, Rishabh Garg, Ritika Borkar, Ritu Gala, Riyad Islam, Robert Clark, Robert Hesse, Roger Waleffe, Rohit Varma Kalidindi, Rohit Watve, Roi Koren, Ron Fan, Ruchika Kharwar, Ruisi Cai, Ruoxi Zhang, Russell J. Hewett, Ryan Prenger, Ryan Timbrook, Ryota Egashira, Sadegh Mahdavi, Sagar Singh Ashutosh Joshi, Sahil Modi, Samuel Kriman, Sandeep Pombra, Sanjay Kariyappa, Sanjeev Satheesh, Santiago Pombo, Saori Kaji, Satish Pasumarthi, Saurav Mishra, Saurav Muralidharan, Scott Hara, Sean Narenthiran, Sebastian Rogawski, Seonjin Na, Seonmyeong Bak, Sepehr Sameni, Seth Poulos, Shahar Mor, Shantanu Acharya, Shaona Ghosh Adam Lord, Sharath Turuvekere Sreenivas, Shaun Kotek, Shaya Gharghabi, Shelby Thomas, Sheng-Chieh Lin, Shibani Likhite, Shiqing Fan, Shiyang Chen, Shreya Gopal, Shrimai Prabhumoye, Shubham Pachori, Shubham Toshniwal, Shuo Zhang, Shuoyang Ding, Shyam Renjith, Shyamala Prayaga, Siddhartha Jain, Simeng Sun, Sirisha Rella, Sirshak Das, Smita Ithape, Sneha Harishchandra S, Somshubra Majumdar, Soumye Singhal, Sri Harsha Singudasu, Sriharsha Niverty, Stas Sergienko, Stefana Gloginic, Stefania Alborghetti, Stephen Ge, Stephen McCullough, Sugam Dipak Devare, Suguna Varshini Velury, Sukrit Rao, Sumeet Kumar Barua, Sunny Gai, Suseella Panguluri, Sushil Koundinyan, Swathi Patnam, Sweta Priyadarshi, Swetha Bhendigeri, Syeda Nahida Akter, Sylendran Arunagiri, Tailling Yuan, Talor Abramovich, Tan Bui, Tan Yu, Terry Kong, Thanh Do, Thomas Gburek, Thorgane Marques, Tiffany Moore, Tijmen Blankevoort, Tim Moon, Timothy Ma, Tiyasa Mitra, Tomasz Grzegorzek, Tomer Asida, Tomer Bar Natan, Tomer Keren, Tomer Ronen, Traian Rebedea, Trenton Starkey, Tugrul Konuk, Twinkle Vashishth, Tyler Condensa, Udi Karpas, Ushnish De, Vahid Noorozi, Vahid Noroozi, Vanshil Atul Shah, Veena Vaidyanathan, Venkat Srinivasan, Venmugil Elango, Victor Cui, Vijay Korthikanti, Vikas Mehta, Virginia Adams, Virginia Wu, Vitaly Kurin, Vitaly Lavrukhin, Vladimir Anisimov, Wan Seo, Wanli Jiang, Wasi Uddin Ahmad, Wei Du, Wei Ping, Wei-Ming Chen, Wendy Quan, Wenliang Dai, Wenwen Gao, Will Jennings, William Zhang, Xiaowei Ren, Xiaowen Xin, Xin Li, Yang Yu, Yangyi Chen, Yaniv Galron, Yashaswi Karnati, Yejin Choi, Yev Meyer, Yi-Fu Wu, Yian Zhang, Ying Lin, Yonatan Geifman, Yonggan Fu, Yoshi Suhara, Youngeun Kwon, Yuan Zhang, Yuki Huang, Zach Moshe, Zhilin Wang, Zhiyu Cheng, Zhongbo Zhu, Zhuolin Yang, Zihan Liu, Zijia Chen, Zijie Yan, Zuhair Ahmed

### [Parcae: Scaling Laws For Stable Looped Language Models](https://arxiv.org/abs/2604.12946)
04/14/26 -- Hayden Prairie, Zachary Novack, Taylor Berg-Kirkpatrick, Daniel Y. Fu

### [Automated Weak-to-Strong Researcher](https://alignment.anthropic.com/2026/automated-w2s-researcher/)
04/14/26 -- Jiaxin Wen, Liang Qiu, Joe Benton, Jan Hendrik Kirchner, Jan Leike

Use autoresearch for weak-to-strong generalization research (in this case, using a Qwen 3 4B base teacher and Qwen 1.5 0.5B chat student). They looked at math (DAPO to AIME), code (easy-to-hard TACO), chat (HelpSteer to RewardBench 2)

### [Self-Distillation Zero: Self-Revision Turns Binary Rewards into Dense Supervision](https://arxiv.org/abs/2604.12002)
04/13/26 -- Yinghui He, Simran Kaur, Adithya Bhaskar, Yongjin Yang, Jiarui Liu, Narutatsu Ri, Liam Fowl, Abhishek Panigrahi, Danqi Chen, Sanjeev Arora

### [What do Language Models Learn and When? The Implicit Curriculum Hypothesis](https://arxiv.org/abs/2604.08510)
04/09/26 -- Emmy Liu, Kaiser Sun, Millicent Li, Isabelle Lee, Lindia Tjuatja, Jen-tse Huang, Graham Neubig

Argue that there’s a natural ordering of basic skills learning in pretraining, which persist across model families. Similar to arguments made in Olmo Hybrid, and “emergent abilities” work.

### [Synthetic Data for any Differentiable Target](https://arxiv.org/abs/2604.08423)
04/09/26 -- Tristan Thrush, Sung Min Park, Herman Brunborg, Luke Bailey, Marcel Roed, Neil Band, Christopher Potts, Tatsunori Hashimoto

Curate synth data for *anything* with dataset policy gradient (even weird metrics like $\lVert l \rVert_2$ or a QR code in the LM head). Think of this as an outer-loop for metagrads.

### [MolmoWeb: Open Visual Web Agent and Open Data for the Open Web](https://arxiv.org/abs/2604.08516)
04/09/26 -- Tanmay Gupta, Piper Wolters, Zixian Ma, Peter Sushko, Rock Yuren Pang, Diego Llanes, Yue Yang, Taira Anderson, Boyuan Zheng, Zhongzheng Ren, Harsh Trivedi, Taylor Blanton, Caleb Ouellette, Winson Han, Ali Farhadi, Ranjay Krishna

### [Behavior Latticing: Inferring User Motivations from Unstructured Interactions](https://arxiv.org/abs/2604.07629)
04/08/26 -- Dora Zhao, Michelle S. Lam, Diyi Yang, Michael S. Bernstein

HCI paper about stringing together “observations” to infer “motivations” behind a user’s interactions with a model.

### [Gym-Anything: Turn any Software into an Agent Environment](https://arxiv.org/abs/2604.06126)
04/07/26 -- Pranjal Aggarwal, Graham Neubig, Sean Welleck

Turns normal software (e.g. Blender envs, AutoCAD, Google Earth, Excel) into training environments

### [Vero: An Open RL Recipe for General Visual Reasoning](https://arxiv.org/abs/2604.04917)
04/06/26 -- Gabriel Sarch, Linrong Cai, Qunzhong Wang, Haoyang Wu, Danqi Chen, Zhuang Liu

### [Better MoE model inference with warp decode](https://cursor.com/blog/warp-decode)
04/06/26 -- Less Wright, Federico Cassano, Zhiyuan Zhang

### [How to Generate Text in One Step](https://one-step-lm.github.io/blog/)
04/04/26 -- Jinwoo Kim, Nicholas M. Boffi

Blog about flow matching models for LM diffusion. They claim to (1) be the first to use cross-entropy loss instead of regression loss for training, (2) perform diffusion within logit space instead of discrete space, (3) use a flow-map and two-time denoiser parameterization to directly predict any-step-to-any-step on the flow-map.

### [Verbalizing LLMs' assumptions to explain and control sycophancy](https://arxiv.org/abs/2604.03058)
04/03/26 -- Myra Cheng, Isabel Sieh, Humishka Zope, Sunny Yu, Lujain Ibrahim, Aryaman Arora, Jared Moore, Desmond Ong, Dan Jurafsky, Diyi Yang

### [Automatic Textbook Formalization](https://arxiv.org/abs/2604.03071)
04/03/26 -- Fabian Gloeckle, Ahmad Rammal, Charles Arnal, Remi Munos, Vivien Cabannes, Gabriel Synnaeve, Amaury Hayat

### [Test-Time Scaling Makes Overtraining Compute-Optimal](https://arxiv.org/abs/2604.01411)
04/01/26 -- Nicholas Roberts, Sungjun Cho, Zhiqi Gao, Tzu-Heng Huang, Albert Wu, Gabriel Orlanski, Avi Trost, Kelly Buchanan, Aws Albarghouthi, Frederic Sala

When doing RL, you can increase the size of num candidates $k$ if you have a smaller model (because it costs less to decode those candidates). So, it’s actually *nicer to have a small, overtrained model if you care about inference costs*. We already knew this from the overtraining paper. 

This paper formalized it with an end-to-end scaling law. It used $\text{maj}@k$ as a downstream metric, and fit task scaling laws (similar to Baghia et al.). Natural follow-up from the Rylan Schaeffer pass@k scaling laws paper.

### [Universal YOCO for Efficient Depth Scaling](https://arxiv.org/abs/2604.01220)
04/01/26 -- Yutao Sun, Li Dong, Tianzhu Ye, Shaohan Huang, Jianyong Wang, Furu Wei

## March

### [MolmoPoint: Better Pointing for VLMs with Grounding Tokens](https://arxiv.org/abs/2603.28069)
03/30/26 -- Christopher Clark, Yue Yang, Jae Sung Park, Zixian Ma, Jieyu Zhang, Rohun Tripathi, Mohammadreza Salehi, Sangho Lee, Taira Anderson, Winson Han, Ranjay Krishna

### [Improving Composer through real-time RL](https://cursor.com/blog/real-time-rl-for-composer)
03/26/26 -- Jacob Jackson, Ben Trapani, Nathan Wang, Wanqi Zhu

### [Composer 2 Technical Report](https://arxiv.org/abs/2603.24477)
03/25/26 -- Cursor

CPT (32K tok), LC extension (256K), SFT (coding tasks) on Kimi K2.5. MXFP8 on B300s w/ AdamW.

RL tricks: No length norm, no std term, no overlong masking, router replay, fast saves (they only transfer a diff of weights from old → new model, which compresses to a much smaller size than the whole model) 

Behavior training: They monitor behavior during training and introduce constraints for “product-specific penalties”: coding style, communication, poor tool calls, leaving TODO items unfinished. Weird concave-down length penalty: “push[es] the model to be quick on easy tasks and think more on hard tasks”.

They have a KL penalty. Apparently most open-source repos calculate KL using $k_3$, which is unbiased but grows exponentially in variance for high values of KL. So, they use the $k_2$ estimate (biased but low variance).

They simply observe mode collapse does not happen. They claim that the effective set of reasoning paths is increasing. Perhaps the "RL doesn't improve pass@k" problem was just a skill issue?

Better NLL indicated better post-RL performance!! 

Unclear why they selected Kimi K2.5 to me… Could have been (1) other models didn’t come out in time, (2) Kimi is actually a better base model for CPT, (3) GLM-5 is overfit to evals.

Really interesting section where they reported their data mix, but did not detail *how they arrived* at that data mix.

### [Reaching Beyond the Mode: RL for Distributional Reasoning in Language Models](https://arxiv.org/abs/2603.24844)
03/25/26 -- Isha Puri, Mehul Damani, Idan Shenfeld, Marzyeh Ghassemi, Jacob Andreas, Yoon Kim

Write *all* answers to a prompt using `<ans_X>` separator tokens. This allows more *coverage* of answers than resampling from a model trained with RLVR. They take a *calibration* angle (following some of Jacob Andreas’ prior work).

### [End-to-End Training for Unified Tokenization and Latent Denoising](https://arxiv.org/abs/2603.22283)
03/23/26 -- Shivam Duggal, Xingjian Bai, Zongze Wu, Richard Zhang, Eli Shechtman, Antonio Torralba, Phillip Isola, William T. Freeman

### [Data valuation for LLMs via Metagradients](https://sungminpark.com/posts/datavalue/)
03/22/26 -- Sung Min Park

Applies metagradients to pretraining and computes value of various data sources (e.g. wikimedia, peS2o, arxiv, …) on GPT-2 at 100M toks. 

The core problem with metagrads is that, in early stages, they “blow up” (you can imagine masking out an example would lead to a completely different train trajectory, so the gradient would be *huge* w.r.t. that example). Using a smaller LR (and other smoothness tricks), allows “metasmoothness” to occur at earlier token counts (increasing the effective steps at which metagrads can be computed). Note, we *need* metasmoothness at all steps because just doing data valuation using the final $N$ steps results in poor prediction of the “ground-truth” attribution (ground-truth is how much the loss goes down when we leave out the source, prediction is the metagrad prediction of how much the loss goes down). They also showed metagrads via micro-annealing wasn’t effective.

A nice except from the end of the post:

> **Data valuation for RL**. A significant component of the modern LLM pipeline is RL during post-training. Extending existing approaches for data valuation to this regime is tricky, however, as the data (e.g., the model’s attempted solution) is generated online by the model itself. We think that a lot of creative approaches are possible here.

### [PivotRL: High Accuracy Agentic Post-Training at Low Compute Cost](https://arxiv.org/abs/2603.21383)
03/22/26 -- Junkeun Yi, Damon Mosk-Aoyama, Baihe Huang, Ritu Gala, Charles Wang, Sugam Dipak Devare, Khushi Bhardwaj, Abhibha Gupta, Oleksii Kuchaiev, Jiantao Jiao, Jian Zhang, Venkat Srinivasan

### [Transformers Attend Over Tokens. Why Not Over Layers?](https://www.youtube.com/watch?v=LSHTkbnmzy4)
03/22/26 -- Jia-Bin Huang

### [Problems with Chinchilla Approach 2: Systematic Biases in IsoFLOP Parabola Fits](https://arxiv.org/abs/2603.22339)
03/21/26 -- Eric Czech, Zhiwei Xu, Yael Elmatad, Yixin Wang, William Held

### [Data-efficient pre-training by scaling synthetic megadocs](https://arxiv.org/abs/2603.18534)
03/19/26 -- Konwoo Kim, Suhas Kotha, Yejin Choi, Tatsunori Hashimoto, Nick Haber, Percy Liang

### [Reasoning over mathematical objects: on-policy reward modeling and test time aggregation](https://arxiv.org/abs/2603.18886)
03/19/26 -- Pranjal Aggarwal, Marjan Ghazvininejad, Seungone Kim, Ilia Kulikov, Jack Lanchantin, Xian Li, Tianjian Li, Bo Liu, Graham Neubig, Anaelia Ovalle, Swarnadeep Saha, Sainbayar Sukhbaatar, Sean Welleck, Jason Weston, Chenxi Whitehouse, Adina Williams, Jing Xu, Ping Yu, Weizhe Yuan, Jingyu Zhang, Wenting Zhao

### [What 81,000 people want from AI](https://www.anthropic.com/features/81k-interviews)
03/18/26 -- Saffron Huang, Shan Carter, Jake Eaton, Sarah Pollack, Dexter Callender III, Nikki Makagiansar, Maria Gonzalez, Sylvie Carr, Jerry Hong, Kunal Handa, Miles McCain, Thomas Millar, Mo Julapalli, Grace Yun, AJ Alt, Chelsea Larsson, Jane Leibrock, Matt Gallivan, Theodore Sumers, Esin Durmus, Matt Kearney, Judy Hanwen Shen, Jack Clark, Michael Stern, Deep Ganguli

### [The Finetuner's Fallacy: When to Pretrain with Your Finetuning Data](https://arxiv.org/abs/2603.16177)
03/17/26 -- Christina Baek, Ricardo Pio Monti, David Schwab, Amro Abbas, Rishabh Adiga, Cody Blakeney, Maximilian Böther, Paul Burstein, Aldo Gael Carranza, Alvin Deng, Parth Doshi, Vineeth Dorna, Alex Fang, Tony Jiang, Siddharth Joshi, Brett W. Larsen, Jason Chan Lee, Katherine L. Mentzer, Luke Merrick, Haakon Mongstad, Fan Pan, Anshuman Suri, Darren Teh, Jason Telanoff, Jack Urbanek, Zhengping Wang, Josh Wills, Haoli Yin, Aditi Raghunathan, J. Zico Kolter, Bogdan Gaza, Ari Morcos, Matthew Leavitt, Pratyush Maini

They introduce <u>supervised pretraining</u> where SFT data is mixed in at very large epoch sizes (e.g. 30x repetition) during pretraining. They show that training a smaller model with interleaved SFT data is sometimes *more* effective than fine-tuning a larger model (e.g. train cost for 1B with SPT is better than 3B fine-tuned after 1T inference tokens).

### [MolmoB0T: Large-Scale Simulation Enables Zero-Shot Manipulation](https://arxiv.org/abs/2603.16861)
03/17/26 -- Abhay Deshpande, Maya Guru, Rose Hendrix, Snehal Jauhri, Ainaz Eftekhar, Rohun Tripathi, Max Argus, Jordi Salvador, Haoquan Fang, Matthew Wallingford, Wilbert Pumacay, Yejin Kim, Quinn Pfeifer, Ying-Chun Lee, Piper Wolters, Omar Rayyan, Mingtong Zhang, Jiafei Duan, Karen Farley, Winson Han, Eli Vanderbilt, Dieter Fox, Ali Farhadi, Georgia Chalvatzaki, Dhruv Shah, Ranjay Krishna

Architecture is Molmo 2 representations shoved (via cross attention) into a Diffusion Transformer (DiT) which generates sets of 16 action blocks at a time using a 500M param transformer. Trained with 1.7M trajectories (232k environments with 8 types of tasks) in simulation, with zero-shot transfer to real-world tasks.

### [Mamba-3: Improved Sequence Modeling using State Space Principles](https://arxiv.org/abs/2603.15569)
03/16/26 -- Aakash Lahoti, Kevin Y. Li, Berlin Chen, Caitlin Wang, Aviv Bick, J. Zico Kolter, Tri Dao, Albert Gu

Various reconfigurations of Mamba 2 lead to a 2x compute efficiency gain (and +0.6pts above Gated DeltaNet)

### [Mixture-of-Depths Attention](https://arxiv.org/abs/2603.15619)
03/16/26 -- Lianghui Zhu, Yuxin Fang, Bencheng Liao, Shijie Wang, Tianheng Cheng, Zilong Huang, Chen Chen, Lai Wei, Yutao Zeng, Ya Wang, Yi Lin, Yu Li, Xinggang Wang

### [Attention Residuals](https://arxiv.org/abs/2603.15031)
03/16/26 -- Kimi Team, Guangyu Chen, Yu Zhang, Jianlin Su, Weixin Xu, Siyuan Pan, Yaoyu Wang, Yucheng Wang, Guanduo Chen, Bohong Yin, Yutian Chen, Junjie Yan, Ming Wei, Y. Zhang, Fanqing Meng, Chao Hong, Xiaotong Xie, Shaowei Liu, Enzhe Lu, Yunpeng Tai, Yanru Chen, Xin Men, Haiqing Guo, Y. Charles, Haoyu Lu, Lin Sui, Jinguo Zhu, Zaida Zhou, Weiran He, Weixiao Huang, Xinran Xu, Yuzhi Wang, Guokun Lai, Yulun Du, Yuxin Wu, Zhilin Yang, Xinyu Zhou

### [V-JEPA 2.1: Unlocking Dense Features in Video Self-Supervised Learning](https://arxiv.org/abs/2603.14482)
03/15/26 -- Lorenzo Mur-Labadia, Matthew Muckley, Amir Bar, Mido Assran, Koustuv Sinha, Mike Rabbat, Yann LeCun, Nicolas Ballas, Adrien Bardes

### [τ -Voice: Benchmarking Full-Duplex Voice Agents on Real-World Domains](https://sierra.ai/-/cdn/document?src=https%3A%2F%2Fcdn.sanity.io%2Ffiles%2Fca4jck6w%2Fproduction%2F534fa64bf36e1d8334bd39efad568ab6d4ec43bc.pdf)
03/14/26 -- Soham Ray, Keshav Dhandhania, Victor Barres, Karthik Narasimhan

### [Neural Thickets: Diverse Task Experts Are Dense Around Pretrained Weights](https://arxiv.org/abs/2603.12228)
03/12/26 -- Yulu Gan, Phillip Isola

### [IsoCompute Playbook: Optimally Scaling Sampling Compute for LLM RL](https://arxiv.org/abs/2603.12151)
03/12/26 -- Zhoujun Cheng, Yutao Xie, Yuxiao Qu, Amrith Setlur, Shibo Hao, Varad Pimpalkhute, Tongtong Liang, Feng Yao, Zhengzhong Liu, Eric Xing, Virginia Smith, Ruslan Salakhutdinov, Zhiting Hu, Taylor Killian, Aviral Kumar

### [Interpreting Black Box Reward Models](https://alignment.openai.com/argo/)
03/11/26 -- Paloma Sodhi, Yueheng Li, Jessica Landon, Eric Wallace, Kai Chen

Learn to *extract rubrics* from reward models (and the rubrics themselves are interpretable, and operate similar to the black-box reward model!). Why can’t we do this for other black-box rewards? Like math, code, IF reward?

### [Scale Dependent Data Duplication](https://arxiv.org/abs/2603.06603)
03/10/26 -- Joshua Kazdan, Noam Levi, Rylan Schaeffer, Jessica Chudnovsky, Abhay Puri, Bo He, Mehmet Donmez, Sanmi Koyejo, David Donoho

Semantic dedupe matters more as you scale up data ablations

### [Many SWE-bench-Passing PRs Would Not Be Merged into Main](https://metr.org/notes/2026-03-10-many-swe-bench-passing-prs-would-not-be-merged-into-main/#reasons-for-rejection)
03/10/26 -- Parker Whitfill, Cheryl Wu, Joel Becker, Nate Rush

### [Improving instruction hierarchy in frontier LLMs](https://openai.com/index/instruction-hierarchy-challenge/)
03/10/26 -- OpenAI

### [PostTrainBench: Can LLM Agents Automate LLM Post-Training?](https://arxiv.org/abs/2603.08640)
03/09/26 -- Ben Rank, Hardik Bhatnagar, Ameya Prabhu, Shira Eisenberg, Karina Nguyen, Matthias Bethge, Maksym Andriushchenko

### [Scalable Training of Mixture-of-Experts Models with Megatron Core](https://arxiv.org/abs/2603.07685)
03/08/26 -- Zijie Yan, Hongxiao Bai, Xin Yao, Dennis Liu, Tong Liu, Hongbin Liu, Pingtian Li, Evan Wu, Shiqing Fan, Li Tao, Robin Zhang, Yuzhong Wang, Shifang Xu, Jack Chang, Xuwen Chen, Kunlun Li, Yan Bai, Gao Deng, Nan Zheng, Vijay Anand Korthikanti, Abhinav Khattar, Ethan He, Soham Govande, Sangkug Lym, Zhongbo Zhu, Qi Zhang, Haochen Yuan, Xiaowei Ren, Deyu Fu, Tailai Ma, Shunkang Zhang, Jiang Shao, Ray Wang, Vasudevan Rengasamy, Rachit Garg, Santosh Bhavani, Xipeng Li, Chandler Zhou, David Wu, Yingcan Wei, Ashwath Aithal, Michael Andersch, Mohammad Shoeybi, Jiajie Yao, June Yang

Training MoEs requires balancing memory, compute and communication. Megatron Core is a pile of tricks, which massively improve throughput when stacked together. Explains TP, CP, DP, PP, EP - MoE requires different parallelism from Attention, getting MoE parallelism correct seems to be an art. Demonstrates SOTA performance on DeepSeek V3 training

### [Learning Next Action Predictors from Human-Computer Interaction](https://arxiv.org/abs/2603.05923)
03/06/26 -- Omar Shaikh, Valentin Teutschbein, Kanishk Gandhi, Yikun Chi, Nick Haber, Thomas Robinson, Nilam Ram, Byron Reeves, Sherry Yang, Michael S. Bernstein, Diyi Yang

New modeling task: predict the next user action.

They create a dataset of 20 users, with all screentime data for 1 month. (this is from the Screenomics dataset). They train LongNAP: Qwen 2.5 VL 7B fine-tuned on their NAP dataset

Task: Given 16 past actions, predict the next 8 actions. Eval setup: (1) single-user generalization (predict the next action for 1 user); (2) cross-user generalization (predict actions for many users). Eval implementation: LLM judge (Gemini 3 Flash). Report [0, 1] of whether the prediction action (in language) matched the action action (on screen). Something with the action wrong but intent correct gets 0.5.

<u>Data is not available due to access restrictions</u>. This is a good problem for future work! (How does one anonymize training data)

### [karpathy/autoresearch](https://github.com/karpathy/autoresearch)
03/06/26 -- Andrej Karpathy

### [Eval awareness in Claude Opus 4.6’s BrowseComp performance](https://www.anthropic.com/research/eval-awareness-browsecomp)
03/06/26 -- Russell Coleman

### [Transducing Language Models](https://openreview.net/forum?id=qOyF214xmg)
03/05/26 -- Vésteinn Snæbjarnarson, Samuel Kiegeland, Tianyu Liu, Reda Boumasmoud, Ryan Cotterell, Tim Vieira

A method to switch tokenizers. Elegantly written.

### [Replaying pre-training data improves fine-tuning](https://arxiv.org/abs/2603.04964)
03/05/26 -- Suhas Kotha, Percy Liang

Resampling pretraining data during fine-tuning usually just prevents the model from forgetting pretraining capabilities. But they show this can *actually improve* posttraining perf.

### [FlashAttention-4: Algorithm and Kernel Pipelining Co-Design for Asymmetric Hardware Scaling](https://arxiv.org/abs/2603.05451)
03/05/26 -- Ted Zadouri, Markus Hoehnerbach, Jay Shah, Timmy Liu, Vijay Thakkar, Tri Dao

FlashAttention for Blackwell.

### [FlexOlmo: Open Language Models for Flexible Data Use](https://www.youtube.com/watch?v=if2ny_vFC00)
03/05/26 -- Sewon Min

### [τ-Knowledge: Evaluating Conversational Agents over Unstructured Knowledge](https://arxiv.org/abs/2603.04370)
03/04/26 -- Quan Shi, Alexandra Zytek, Pedram Razavi, Karthik Narasimhan, Victor Barres

### [Beyond Language Modeling: An Exploration of Multimodal Pretraining](https://arxiv.org/abs/2603.03276)
03/03/26 -- Shengbang Tong, David Fan, John Nguyen, Ellis Brown, Gaoyue Zhou, Shengyi Qian, Boyang Zheng, Théophane Vallaeys, Junlin Han, Rob Fergus, Naila Murray, Marjan Ghazvininejad, Mike Lewis, Nicolas Ballas, Amir Bar, Michael Rabbat, Jakob Verbeek, Luke Zettlemoyer, Koustuv Sinha, Yann LeCun, Saining Xie

Image-Text pretraining helps image tasks but does not help text tasks. Basically, adding images does not improve or hurt text loss

### [Speculative Speculative Decoding](https://arxiv.org/abs/2603.03251)
03/03/26 -- Tanishq Kumar, Tri Dao, Avner May

Speculative decoding has a draft and verify step. This paper does the draft for the next set of outputs *during* the verify step, leading to speedups.

### [CS 336: Language Modeling from Scratch](https://cs336.stanford.edu/)
03/26 -- Tatsunori Hashimoto, Percy Liang

## February

### [Qwen3-Coder-Next Technical Report](https://arxiv.org/abs/2603.00729)
02/28/26 -- Ruisheng Cao, Mouxiang Chen, Jiawei Chen, Zeyu Cui, Yunlong Feng, Binyuan Hui, Yuheng Jing, Kaixin Li, Mingze Li, Junyang Lin, Zeyao Ma, Kashun Shum, Xuwu Wang, Jinxi Wei, Jiaxi Yang, Jiajun Zhang, Lei Zhang, Zongmeng Zhang, Wenting Zhao, Fan Zhou

### [Don't Ignore the Tail: Decoupling top-K Probabilities for Efficient Language Model Distillation](https://arxiv.org/abs/2602.20816)
02/24/26 -- Sayantan Dasgupta, Trevor Cohn, Timothy Baldwin

### [On Data Engineering for Scaling LLM Terminal Capabilities](https://arxiv.org/abs/2602.21193)
02/24/26 -- Renjie Pi, Grace Lam, Mohammad Shoeybi, Pooya Jannaty, Bryan Catanzaro, Wei Ping

### [Beyond a Single Extractor: Re-thinking HTML-to-Text Extraction for LLM Pretraining](https://arxiv.org/abs/2602.19548)
02/23/26 -- Jeffrey Li, Josh Gardner, Doug Kang, Fangping Shi, Karanjeet Singh, Chun-Liang Li, Herumb Shandilya, David Hall, Oncel Tuzel, Percy Liang, Ludwig Schmidt, Hadi Pour Ansari, Fartash Faghri

### [Why SWE-bench Verified no longer measures frontier coding capabilities](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/)
02/23/26 -- OpenAI

### [Scaling Open Discrete Audio Foundation Models with Interleaved Semantic, Acoustic, and Text Tokens](https://arxiv.org/abs/2602.16687)
02/18/26 -- Potsawee Manakul, Woody Haosheng Gan, Martijn Bartelds, Guangzhi Sun, William Held, Diyi Yang

They train “cold start” and “warm start” audio LMs (warm start being Qwen 0.6B and 1.7B) and (cold start being 135M-940xC, 600M-90xC, 1.7B-18xC, 4B-4.5xC)

### [World Action Models are Zero-shot Policies](https://arxiv.org/abs/2602.15922)
02/17/26 -- Seonghyeon Ye, Yunhao Ge, Kaiyuan Zheng, Shenyuan Gao, Sihyun Yu, George Kurian, Suneel Indupuri, You Liang Tan, Chuning Zhu, Jiannan Xiang, Ayaan Malik, Kyungmin Lee, William Liang, Nadun Ranawaka, Jiasheng Gu, Yinzhen Xu, Guanzhi Wang, Fengyuan Hu, Avnish Narayan, Johan Bjorck, Jing Wang, Gwanghyun Kim, Dantong Niu, Ruijie Zheng, Yuqi Xie, Jimmy Wu, Qi Wang, Ryan Julian, Danfei Xu, Yilun Du, Yevgen Chebotar, Scott Reed, Jan Kautz, Yuke Zhu, Linxi "Jim" Fan, Joel Jang

### [GLM-5: from Vibe Coding to Agentic Engineering](https://arxiv.org/abs/2602.15763)
02/17/26 -- GLM-5-Team, Aohan Zeng, Xin Lv, Zhenyu Hou, Zhengxiao Du, Qinkai Zheng, Bin Chen, Da Yin, Chendi Ge, Chenghua Huang, Chengxing Xie, Chenzheng Zhu, Congfeng Yin, Cunxiang Wang, Gengzheng Pan, Hao Zeng, Haoke Zhang, Haoran Wang, Huilong Chen, Jiajie Zhang, Jian Jiao, Jiaqi Guo, Jingsen Wang, Jingzhao Du, Jinzhu Wu, Kedong Wang, Lei Li, Lin Fan, Lucen Zhong, Mingdao Liu, Mingming Zhao, Pengfan Du, Qian Dong, Rui Lu, Shuang-Li, Shulin Cao, Song Liu, Ting Jiang, Xiaodong Chen, Xiaohan Zhang, Xuancheng Huang, Xuezhen Dong, Yabo Xu, Yao Wei, Yifan An, Yilin Niu, Yitong Zhu, Yuanhao Wen, Yukuo Cen, Yushi Bai, Zhongpei Qiao, Zihan Wang, Zikang Wang, Zilin Zhu, Ziqiang Liu, Zixuan Li, Bojie Wang, Bosi Wen, Can Huang, Changpeng Cai, Chao Yu, Chen Li, Chengwei Hu, Chenhui Zhang, Dan Zhang, Daoyan Lin, Dayong Yang, Di Wang, Ding Ai, Erle Zhu, Fangzhou Yi, Feiyu Chen, Guohong Wen, Hailong Sun, Haisha Zhao, Haiyi Hu, Hanchen Zhang, Hanrui Liu, Hanyu Zhang, Hao Peng, Hao Tai, Haobo Zhang, He Liu, Hongwei Wang, Hongxi Yan, Hongyu Ge, Huan Liu, Huanpeng Chu, Jia'ni Zhao, Jiachen Wang, Jiajing Zhao, Jiamin Ren, Jiapeng Wang, Jiaxin Zhang, Jiayi Gui, Jiayue Zhao, Jijie Li, Jing An, Jing Li, Jingwei Yuan, Jinhua Du, Jinxin Liu, Junkai Zhi, Junwen Duan, Kaiyue Zhou, Kangjian Wei, Ke Wang, Keyun Luo, Laiqiang Zhang, Leigang Sha, Liang Xu, Lindong Wu, Lintao Ding, Lu Chen, Minghao Li, Nianyi Lin, Pan Ta, Qiang Zou, Rongjun Song, Ruiqi Yang, Shangqing Tu, Shangtong Yang, Shaoxiang Wu, Shengyan Zhang, Shijie Li, Shuang Li, Shuyi Fan, Wei Qin, Wei Tian, Weining Zhang, Wenbo Yu, Wenjie Liang, Xiang Kuang, Xiangmeng Cheng, Xiangyang Li, Xiaoquan Yan, Xiaowei Hu, Xiaoying Ling, Xing Fan, Xingye Xia, Xinyuan Zhang, Xinze Zhang, Xirui Pan, Xu Zou, Xunkai Zhang, Yadi Liu, Yandong Wu, Yanfu Li, Yidong Wang, Yifan Zhu, Yijun Tan, Yilin Zhou, Yiming Pan, Ying Zhang, Yinpei Su, Yipeng Geng, Yong Yan, Yonglin Tan, Yuean Bi, Yuhan Shen, Yuhao Yang, Yujiang Li, Yunan Liu, Yunqing Wang, Yuntao Li, Yurong Wu, Yutao Zhang, Yuxi Duan, Yuxuan Zhang, Zezhen Liu, Zhengtao Jiang, Zhenhe Yan, Zheyu Zhang, Zhixiang Wei, Zhuo Chen, Zhuoer Feng, Zijun Yao, Ziwei Chai, Ziyuan Wang, Zuzhou Zhang, Bin Xu, Minlie Huang, Hongning Wang, Juanzi Li, Yuxiao Dong, Jie Tang

### [ÜberWeb: Insights from Multilingual Curation for a 20-Trillion-Token Dataset](https://arxiv.org/abs/2602.15210)
02/16/26 -- DatologyAI, :, Aldo Gael Carranza, Kaleigh Mentzer, Ricardo Pio Monti, Alex Fang, Alvin Deng, Amro Abbas, Anshuman Suri, Brett Larsen, Cody Blakeney, Darren Teh, David Schwab, Diego Kiner, Fan Pan, Haakon Mongstad, Haoli Yin, Jack Urbanek, Jason Lee, Jason Telanoff, Josh Wills, Luke Merrick, Maximilian Böther, Parth Doshi, Paul Burstein, Pratyush Maini, Rishabh Adiga, Siddharth Joshi, Spandan Das, Tony Jiang, Vineeth Dorna, Zhengping Wang, Bogdan Gaza, Ari Morcos, Matthew Leavitt

### [“We are near the end of the exponential” · Dario Amodei](https://www.youtube.com/watch?v=n1E9IZfvGMA)
02/13/26 -- Dwarkesh Patel

### [Olmix: A Framework for Data Mixing Throughout LM Development](https://arxiv.org/abs/2602.12237)
02/12/26 -- Mayee F. Chen, Tyler Murray, David Heineman, Matt Jordan, Hannaneh Hajishirzi, Christopher Ré, Luca Soldaini, Kyle Lo

### [Weight Decay Improves Language Model Plasticity](https://arxiv.org/abs/2602.11137)
02/11/26 -- Tessa Han, Sebastian Bordt, Hanlin Zhang, Sham Kakade

### [DFlash: Block Diffusion for Flash Speculative Decoding](https://arxiv.org/abs/2602.06036)
02/05/26 -- Jian Chen, Yesheng Liang, Zhijian Liu

A now standard speculative decoding method these days

### [Multi-Token Prediction via Self-Distillation](https://arxiv.org/abs/2602.06019)
02/05/26 -- John Kirchenbauer, Abhimanyu Hans, Brian Bartoldson, Micah Goldblum, Ashwinee Panda, Tom Goldstein

From [Rosinality](<https://x.com/rosinality/status/2037168177709294045>): Self-distillation to improve the acceptance rates of MTP. Also, tried to increase the number of MTP heads by initializing them with previous heads.

### [Building a C compiler with a team of parallel Claudes](https://www.anthropic.com/research/building-c-compiler)
02/05/26 -- Nicholas Carlini

### [Quantifying infrastructure noise in agentic coding evals](https://www.anthropic.com/research/infrastructure-noise)
02/05/26 -- Gian Segato

### [Generative Modeling via Drifting](https://arxiv.org/abs/2602.04770)
02/04/26 -- Mingyang Deng, He Li, Tianhong Li, Yilun Du, Kaiming He

### [Anytime Pretraining: Horizon-Free Learning-Rate Schedules with Weight Averaging](https://arxiv.org/abs/2602.03702)
02/03/26 -- Alexandru Meterez, Pranav Ajit Nair, Depen Morwani, Cengiz Pehlevan, Sham Kakade

### [Maximum Likelihood Reinforcement Learning](https://arxiv.org/abs/2602.02710)
02/02/26 -- Fahim Tajwar, Guanning Zeng, Yueer Zhou, Yuda Song, Daman Arora, Yiding Jiang, Jeff Schneider, Ruslan Salakhutdinov, Haiwen Feng, Andrea Zanette

RLVR optimizing pass@k instead of pass@1 (same exact setup, but normalize by pass rate rather than std dev)

### [Kimi K2.5: Visual Agentic Intelligence](https://arxiv.org/abs/2602.02276)
02/02/26 -- Kimi Team, Tongtong Bai, Yifan Bai, Yiping Bao, S. H. Cai, Yuan Cao, Ziwei Chai, Y. Charles, H. S. Che, Cheng Chen, Guanduo Chen, Huarong Chen, Jia Chen, Jianlong Chen, Jun Chen, Kefan Chen, Liang Chen, Ruijue Chen, Xinhao Chen, Yanru Chen, Yanxu Chen, Yicun Chen, Yimin Chen, Yingjiang Chen, Yuankun Chen, Yujie Chen, Yutian Chen, Zhirong Chen, Ziwei Chen, Dazhi Cheng, Yean Cheng, Minghan Chu, Jialei Cui, Jiaqi Deng, Muxi Diao, Hao Ding, Mengfan Dong, Mengnan Dong, Yuxin Dong, Yuhao Dong, Angang Du, Chenzhuang Du, Dikang Du, Lingxiao Du, Yulun Du, Yu Fan, Shengjun Fang, Qiulin Feng, Yichen Feng, Garimugai Fu, Kelin Fu, Hongcheng Gao, Tong Gao, Yuyao Ge, Shangyi Geng, Chengyang Gong, Xiaochen Gong, Zhuoma Gongque, Qizheng Gu, Xinran Gu, Yicheng Gu, Longyu Guan, Shuhao Guan, Yuanying Guo, Xiaoru Hao, Dailan He, Tianhong He, Weiran He, Wenyang He, Yibo He, Yunjia He, Chao Hong, Hao Hu, Jiaxi Hu, Yangyang Hu, Zhenxing Hu, Ke Huang, Ruiyuan Huang, Weixiao Huang, Zhiqi Huang, Chaobo Jia, Tao Jiang, Zhejun Jiang, Xinyi Jin, Yu Jing, Guokun Lai, Aidi Li, C. Li, Cheng Li, Fang Li, Guanghe Li, Guanyu Li, Haitao Li, Haoyang Li, Jia Li, Jingwei Li, Junxiong Li, Lincan Li, Mo Li, Weihong Li, Wentao Li, Xinhang Li, Xinhao Li, Yang Li, Yanhao Li, Yiwei Li, Yuxiao Li, Zhaowei Li, Zhaoxi Li, Zheming Li, Weilong Liao, Jiawei Lin, Xiaohan Lin, Yibo Lin, Zhishan Lin, Zichao Lin, Cheng Liu, Chenyu Liu, Hongzhang Liu, Liang Liu, Shaowei Liu, Shudong Liu, Shuran Liu, Tianwei Liu, Tianyu Liu, Weizhou Liu, Xiangyan Liu, Yangyang Liu, Yanming Liu, Yibo Liu, Yuanxin Liu, Zhengying Liu, Zhongnuo Liu, Enzhe Lu, Haoyu Lu, Zhiyuan Lu, G. Luo, Junyu Luo, Tongxu Luo, Yashuo Luo, Long Ma, Shaoguang Mao, Yuan Mei, Xin Men, Fanqing Meng, Zhiyong Meng, Yibo Miao, Minqing Ni, Kun Ouyang, Siyuan Pan, Bo Pang, Yuchao Qian, Ruoyu Qin, Zeyu Qin, Jiezhong Qiu, Bowen Qu, Zeyu Shang, Youbo Shao, Tianxiao Shen, Zhennan Shen, Juanfeng Shi, Lidong Shi, Shengyuan Shi, Feifan Song, Pengwei Song, Tianhui Song, Xiaoxi Song, Hongjin Su, Jianlin Su, Zhaochen Su, Lin Sui, Jinsong Sun, Junyao Sun, Tongyu Sun, Flood Sung, Yunpeng Tai, Chuning Tang, Heyi Tang, Xiaojuan Tang, Zhengyang Tang, Jiawen Tao, Shiyuan Teng, Chaoran Tian, Pengfei Tian, Bowen Wang, Chensi Wang, Chuang Wang, Congcong Wang, Dingkun Wang, Dinglu Wang, Dongliang Wang, Feng Wang, Hailong Wang, Haiming Wang, Hao Wang, Hengzhi Wang, Huaqing Wang, Hui Wang, Jiahao Wang, Jinhong Wang, Jiuzheng Wang, Kaixin Wang, Linian Wang, Qibin Wang, Shengjie Wang, Shuyi Wang, Si Wang, Wei Wang, Xiaochen Wang, Xinyuan Wang, Yao Wang, Yejie Wang, Yipu Wang, Yiqin Wang, Yucheng Wang, Yuzhi Wang, Zhaoji Wang, Zhaowei Wang, Zhengtao Wang, Zhexu Wang, Zifan Wang, Zihan Wang, Zizhe Wang, Chu Wei, Ming Wei, Chuan Wen, Zichen Wen, Chengjie Wu, Haoning Wu, Junyan Wu, Rucong Wu, Wenhao Wu, Yuefeng Wu, Yuhao Wu, Yuxin Wu, Zijian Wu, Chenjun Xiao, Jin Xie, Xiaotong Xie, Yuchong Xie, Bowei Xing, Boyu Xu, Jianfan Xu, Jing Xu, Jinjing Xu, L. H. Xu, Lin Xu, Suting Xu, Weixin Xu, Xinbo Xu, Xinran Xu, Yangchuan Xu, Yichang Xu, Yuemeng Xu, Zelai Xu, Ziyao Xu, Junjie Yan, Yuzi Yan, Guangyao Yang, Hao Yang, Junwei Yang, Kai Yang, Ningyuan Yang, Xiaofei Yang, Xinlong Yang, Xinyu Yang, Ying Yang, Yi Yang, Zhen Yang, Zhilin Yang, Zonghan Yang, Haotian Yao, Dan Ye, Haoran Ye, Wenjie Ye, Zhuorui Ye, Peng Yebo, Bohong Yin, Chengzhen Yu, Longhui Yu, Tao Yu, Tianxiang Yu, Enming Yuan, Mengjie Yuan, Xiaokun Yuan, Yang Yue, Weihao Zeng, Dunyuan Zha, Haobing Zhan, Dehao Zhang, Hao Zhang, Jin Zhang, Puqi Zhang, Qiao Zhang, Rui Zhang, Xiaobin Zhang, Xiaoyun Zhang, Y. Zhang, Yadong Zhang, Yangkun Zhang, Yichi Zhang, Yizhi Zhang, Yongting Zhang, Yu Zhang, Yushun Zhang, Yutao Zhang, Yutong Zhang, Zheng Zhang, Chenguang Zhao, Feifan Zhao, Jinxiang Zhao, Shuai Zhao, Xiangyu Zhao, Xuanle Zhao, Yikai Zhao, Zijia Zhao, Huabin Zheng, Ruihan Zheng, Shaojie Zheng, Tengyang Zheng, Junfeng Zhong, Longguang Zhong, Weiming Zhong, M. Zhou, Runjie Zhou, Xinyu Zhou, Zaida Zhou, Jinguo Zhu, Liya Zhu, Xinhao Zhu, Yuxuan Zhu, Zhen Zhu, Jingze Zhuang, Weiyu Zhuang, Ying Zou, Xinxing Zu

### [An Empirical Study on Noisy Data and LLM Pretraining Loss Divergence](https://arxiv.org/abs/2602.02400)
02/02/26 -- Qizhen Zhang, Ankush Garg, Jakob Foerster, Niladri Chatterji, Kshitiz Malik, Mike Lewis

Noisy LLM pretraining data can eventually cause divergence (a spike that cannot be recovered). This shows that even with just 15% noisy data, you can reliably cause spikes (which don’t always happen! it depends on the random seed). They show **data cleaning** and **QK-layernorm** can be effective interventions.

### [SWE-Universe: Scale Real-World Verifiable Environments to Millions](https://arxiv.org/abs/2602.02361)
02/02/26 -- Mouxiang Chen, Lei Zhang, Yunlong Feng, Xuwu Wang, Wenting Zhao, Ruisheng Cao, Jiaxi Yang, Jiawei Chen, Mingze Li, Zeyao Ma, Hao Ge, Zongmeng Zhang, Zeyu Cui, Dayiheng Liu, Jingren Zhou, Jianling Sun, Junyang Lin, Binyuan Hui, Zhongxin Liu

## January

### [Training LLMs with Fault Tolerant HSDP on 100,000 GPUs](https://arxiv.org/abs/2602.00277)
01/30/26 -- Omkar Salpekar, Rohan Varma, Kenny Yu, Vladimir Ivanov, Yang Wang, Ahmed Sharif, Min Si, Shawn Xu, Feng Tian, Shengbao Zheng, Tristan Rice, Ankush Garg, Shangfu Peng, Shreyas Siravara, Wenyin Fu, Rodrigo de Castro, Adithya Gangidi, Andrey Obraztsov, Sharan Narang, Sergey Edunov, Maxim Naumov, Chunqiang Tang, Mathew Oldham

### [Golden Goose: A Simple Trick to Synthesize Unlimited RLVR Tasks from Unverifiable Internet Text](https://arxiv.org/abs/2601.22975)
01/30/26 -- Ximing Lu, David Acuna, Jaehun Jung, Jian Hu, Di Zhang, Shizhe Diao, Yunheng Zou, Shaokun Zhang, Brandon Cui, Mingjie Liu, Hyunwoo Kim, Prithviraj Ammanabrolu, Jan Kautz, Yi Dong, Yejin Choi

### [Shaping capabilities with token-level data filtering](https://arxiv.org/abs/2601.21571)
01/29/26 -- Neil Rathi, Alec Radford

### [Reinforcement Learning via Self-Distillation](https://arxiv.org/abs/2601.20802)
01/28/26 -- Jonas Hübotter, Frederike Lübeck, Lejs Behric, Anton Baumann, Marco Bagatella, Daniel Marta, Ido Hakimi, Idan Shenfeld, Thomas Kleine Buening, Carlos Guestrin, Andreas Krause

### [Self-Distillation Enables Continual Learning](https://arxiv.org/abs/2601.19897)
01/27/26 -- Idan Shenfeld, Mehul Damani, Jonas Hübotter, Pulkit Agrawal

### [Self-Distilled Reasoner: On-Policy Self-Distillation for Large Language Models](https://arxiv.org/abs/2601.18734)
01/26/26 -- Siyan Zhao, Zhihui Xie, Mengchen Liu, Jing Huang, Guan Pang, Feiyu Chen, Aditya Grover

### [Reuse your FLOPs: Scaling RL on Hard Problems by Conditioning on Very Off-Policy Prefixes](https://arxiv.org/abs/2601.18795)
01/26/26 -- Amrith Setlur, Zijian Wang, Andrew Cohen, Paria Rashidinejad, Sang Michael Xie

### [Endless Terminals: Scaling RL Environments for Terminal Agents](https://arxiv.org/abs/2601.16443)
01/23/26 -- Kanishk Gandhi, Shivam Garg, Noah D. Goodman, Dimitris Papailiopoulos

### [A Scalable Measure of Loss Landscape Curvature for Analyzing the Training Dynamics of LLMs](https://arxiv.org/abs/2601.16979)
01/23/26 -- Dayal Singh Kalra, Jean-Christophe Gagnon-Audet, Andrey Gromov, Ishita Mediratta, Kelvin Niu, Alexander H Miller, Michael Shvartsman

### [CSCI-GA 3033: Building LLM Reasoners](https://gregdurrett.github.io/courses/sp2026/index.html)
01/23/26 -- Greg Durrett

### [Learning to Discover at Test Time](https://test-time-training.github.io/discover/)
01/22/26 -- Mert Yuksekgonul, Daniel Koceja, Xinhao Li, Federico Bianchi, Jed McCaleb, Xiaolong Wang, Jan Kautz, Yejin Choi, James Zou, Carlos Guestrin, Yu Sun

A TTT setup for "discovery" problems (e.g. kernel optimization). Four changes from typical RLVR setup:

1. Gradient updates — Replaces normal RLVR with “entropic + adaptive beta” RL. So, instead of maximizing mean rewards (`rewards - rewards.mean()`), they maximize max rewards (`rewards - rewards.max()`). Now, you obviously can’t take a gradient over a max, so they use a softmax-like operation, with a beta parameter to control how much we care about max vs. mean.
2. Sampler (PUCT) — Instead of sampling rollouts from scratch, they sample from partial solutions. A “partial rollout” is a fully completed sample (e.g. a working Kernel, but one which could be optimized more). They keep a buffer of partial solutions. Then, sample $n$ partial rollouts from the buffer (they choose 8) and use your LLM to sample $m$ completions per partial rollout (they choose 64). They “grade” partial completions ($Q(s)$) by the <u>max</u> performance of rollouts. PUCT doesn’t only select “states with high reward” (they have a $\epsilon$-greedy baseline which selects the best rollout so far with $\epsilon$ prob. and from scratch with $1-\epsilon$ prob.), PUCT selects “high reward states that haven’t been expanded much yet”
3. Batch Updates — Combining points 1 and 2, you only calculate advantages across rollouts <u>sharing an initial state</u>. (This is because the math on point 1 requires you to take the max of actions on the same state)
4. Importance sampling correction (fix for logprob mismatch) — Because of mismatch between sampler weights and trainer weights, they have an additional term in the reward to fix bias.

My thoughts: The fancy stuff (adaptive beta, PUCT) is not *that* helpful (but the two ideas of (1) weight updates with max reward, and (2) sampling partial solutions based on max reward are good). More elegant than AlphaEvolve. A better version of PUCT is probably the low-hanging fruit. I’m skeptical of the ablations *only on the GPU task*.

### [Cosmos Policy: Fine-Tuning Video Models for Visuomotor Control and Planning](https://arxiv.org/abs/2601.16163)
01/22/26 -- Moo Jin Kim, Yihuai Gao, Tsung-Yi Lin, Yen-Chen Lin, Yunhao Ge, Grace Lam, Percy Liang, Shuran Song, Ming-Yu Liu, Chelsea Finn, Jinwei Gu

### [Designing AI-resistant technical evaluations](https://www.anthropic.com/research/AI-resistant-technical-evaluations)
01/21/26 -- Tristan Hume

### [APEX-Agents](https://arxiv.org/abs/2601.14242)
01/20/26 -- Bertie Vidgen, Austin Mann, Abby Fennelly, John Wright Stanly, Lucas Rothman, Marco Burstein, Julien Benchek, David Ostrofsky, Anirudh Ravichandran, Debnil Sur, Neel Venugopal, Alannah Hsia, Isaac Robinson, Calix Huang, Olivia Varones, Daniyal Khan, Michael Haines, Austin Bridges, Jesse Boyle, Koby Twist, Zach Richards, Chirag Mahapatra, Brendan Foody, Osvald Nitski

### [Towards Execution-Grounded Automated AI Research](https://arxiv.org/abs/2601.14525)
01/20/26 -- Chenglei Si, Zitong Yang, Yejin Choi, Emmanuel Candès, Diyi Yang, Tatsunori Hashimoto

### [CooperBench: Why Coding Agents Cannot be Your Teammates Yet](https://arxiv.org/abs/2601.13295)
01/19/26 -- Arpandeep Khatua, Hao Zhu, Peter Tran, Arya Prabhudesai, Frederic Sadrieh, Johann K. Lieberwirth, Xinkai Yu, Yicheng Fu, Michael J. Ryan, Jiaxin Pei, Diyi Yang

### [Beyond Softmax — Linear Attention](https://www.youtube.com/watch?v=pUCWwGR5WmQ)
01/17/26 -- Jia-Bin Huang

### [AI models are showing a greater ability to find and exploit vulnerabilities on realistic cyber ranges](https://www.anthropic.com/research/cyber-toolkits-update)
01/16/26 -- Anthropic Frontier Red Team

### [How scientists are using Claude to accelerate research and discovery](https://www.anthropic.com/news/accelerating-scientific-research)
01/15/26 -- Anthropic

### [Are AI Evals Broken? · Pavel Izmailov](https://www.youtube.com/watch?v=2WP4jab4F30)
01/15/26 -- Matt Turck

### [CS 8803: Large Language Models](https://cocoxu.github.io/CS8803-LLM-spring2026/)
01/12/26 -- Wei Xu

### [Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents)
01/09/26 -- Mikaela Grace, Jeremy Hadfield, Rodrigo Olivares, Jiri De Jonghe

### [From Entropy to Epiplexity: Rethinking Information for Computationally Bounded Intelligence](https://arxiv.org/abs/2601.03220)
01/06/26 -- Marc Finzi, Shikai Qiu, Yiding Jiang, Pavel Izmailov, J. Zico Kolter, Andrew Gordon Wilson

### [MiMo-V2-Flash Technical Report](https://arxiv.org/abs/2601.02780)
01/06/26 -- Mimo Team, Bangjun Xiao, Bingquan Xia, Bo Yang, Bofei Gao, Bowen Shen, Chen Zhang, Chenhong He, Chiheng Lou, Fuli Luo, Gang Wang, Gang Xie, Hailin Zhang, Hanglong Lv, Hanyu Li, Heyu Chen, Hongshen Xu, Houbin Zhang, Huaqiu Liu, Jiangshan Duo, Jianyu Wei, Jiebao Xiao, Jinhao Dong, Jun Shi, Junhao Hu, Kainan Bao, Kang Zhou, Lei Li, Liang Zhao, Linghao Zhang, Peidian Li, Qianli Chen, Shaohui Liu, Shihua Yu, Shijie Cao, Shimao Chen, Shouqiu Yu, Shuo Liu, Tianling Zhou, Weijiang Su, Weikun Wang, Wenhan Ma, Xiangwei Deng, Bohan Mao, Bowen Ye, Can Cai, Chenghua Wang, Chengxuan Zhu, Chong Ma, Chun Chen, Chunan Li, Dawei Zhu, Deshan Xiao, Dong Zhang, Duo Zhang, Fangyue Liu, Feiyu Yang, Fengyuan Shi, Guoan Wang, Hao Tian, Hao Wu, Heng Qu, Hongfei Yi, Hongxu An, Hongyi Guan, Xing Zhang, Yifan Song, Yihan Yan, Yihao Zhao, Yingchun Lai, Yizhao Gao, Yu Cheng, Yuanyuan Tian, Yudong Wang, Zhen Tang, Zhengju Tang, Zhengtao Wen, Zhichao Song, Zhixian Zheng, Zihan Jiang, Jian Wen, Jiarui Sun, Jiawei Li, Jinlong Xue, Jun Xia, Kai Fang, Menghang Zhu, Nuo Chen, Qian Tu, Qihao Zhang, Qiying Wang, Rang Li, Rui Ma, Shaolei Zhang, Shengfan Wang, Shicheng Li, Shuhao Gu, Shuhuai Ren, Sirui Deng, Tao Guo, Tianyang Lu, Weiji Zhuang, Weikang Zhang, Weimin Xiong, Wenshan Huang, Wenyu Yang, Xin Zhang, Xing Yong, Xu Wang, Xueyang Xie, Yilin Jiang, Yixin Yang, Yongzhe He, Yu Tu, Yuanliang Dong, Yuchen Liu, Yue Ma, Yue Yu, Yuxing Xiang, Zhaojun Huang, Zhenru Lin, Zhipeng Xu, Zhiyang Chen, Zhonghua Deng, Zihan Zhang, Zihao Yue

### [DatBench: Discriminative, Faithful, and Efficient VLM Evaluations](https://arxiv.org/abs/2601.02316)
01/05/26 -- Siddharth Joshi, Haoli Yin, Rishabh Adiga, Ricardo Monti, Aldo Carranza, Alex Fang, Alvin Deng, Amro Abbas, Brett Larsen, Cody Blakeney, Darren Teh, David Schwab, Fan Pan, Haakon Mongstad, Jack Urbanek, Jason Lee, Jason Telanoff, Josh Wills, Kaleigh Mentzer, Luke Merrick, Parth Doshi, Paul Burstein, Pratyush Maini, Scott Loftin, Spandan Das, Tony Jiang, Vineeth Dorna, Zhengping Wang, Bogdan Gaza, Ari Morcos, Matthew Leavitt

### [CS 525: Training Data for AI](https://ludwigschmidt.github.io/cs525-winter2026-website/)
01/05/26 -- Ludwig Schmidt

### [How mHC Reinvents Residual Connections](https://www.youtube.com/watch?v=jYn_1PpRzxI)
01/05/26 -- Jia-Bin Huang

## December 2025

### [MiMo-Audio: Audio Language Models are Few-Shot Learners](https://arxiv.org/abs/2512.23808)
12/29/25 -- Core Team, Dong Zhang, Gang Wang, Jinlong Xue, Kai Fang, Liang Zhao, Rui Ma, Shuhuai Ren, Shuo Liu, Tao Guo, Weiji Zhuang, Xin Zhang, Xingchen Song, Yihan Yan, Yongzhe He, Cici, Bowen Shen, Chengxuan Zhu, Chong Ma, Chun Chen, Heyu Chen, Jiawei Li, Lei Li, Menghang Zhu, Peidian Li, Qiying Wang, Sirui Deng, Weimin Xiong, Wenshan Huang, Wenyu Yang, Yilin Jiang, Yixin Yang, Yuanyuan Tian, Yue Ma, Yue Yu, Zihan Zhang, Zihao Yue, Bangjun Xiao, Bingquan Xia, Bofei Gao, Bowen Ye, Can Cai, Chang Liu, Chenhong He, Chunan Li, Dawei Zhu, Duo Zhang, Fengyuan Shi, Guoan Wang, Hailin Zhang, Hanglong Lv, Hanyu Li, Hao Tian, Heng Qu, Hongshen Xu, Houbin Zhang, Huaqiu Liu, Jiangshan Duo, Jianguang Zuo, Jianyu Wei, Jiebao Xiao, Jinhao Dong, Jun Shi, Junhao Hu, Kainan Bao, Kang Zhou, Linghao Zhang, Meng Chen, Nuo Chen, Peng Zhang, Qianli Chen, Qiantong Wang, Rang Li, Shaohui Liu, Shengfan Wang, Shicheng Li, Shihua Yu, Shijie Cao, Shimao Chen, Shuhao Gu, Weikun Wang, Wenhan Ma, Xiangwei Deng, Xing Yong, Xing Zhang, Xu Wang, Yifan Song, Yihao Zhao, Yingbo Zhao, Yizhao Gao, Yu Cheng, Yu Tu, Yudong Wang, Zhaojun Huang, Zhengju Tang, Zhenru Lin, Zhichao Song, Zhipeng Xu, Zhixian Zheng, Zihan Jiang

### [TokSuite: Measuring the Impact of Tokenizer Choice on Language Model Behavior](https://arxiv.org/abs/2512.20757)
12/23/25 -- Gül Sena Altıntaş, Malikeh Ehghaghi, Brian Lester, Fengyuan Liu, Wanru Zhao, Marco Ciccone, Colin Raffel

### [Monitoring Monitorability](https://cdn.openai.com/pdf/d57827c6-10bc-47fe-91aa-0fde55bd3901/monitoring-monitorability.pdf)
12/20/25 -- Melody Y. Guan, Miles Wang, Micah Carroll, Zehao Dou, Annie Y. Wei, Marcus Williams, Benjamin Arnav, Joost Huizinga, Ian Kivlichan, Mia Glaese, Jakub Pachocki, Bowen Baker

### [DeepSeek-V3.2: Pushing the Frontier of Open Large Language Models](https://arxiv.org/abs/2512.02556)
12/02/25 -- DeepSeek-AI, Aixin Liu, Aoxue Mei, Bangcai Lin, Bing Xue, Bingxuan Wang, Bingzheng Xu, Bochao Wu, Bowei Zhang, Chaofan Lin, Chen Dong, Chengda Lu, Chenggang Zhao, Chengqi Deng, Chenhao Xu, Chong Ruan, Damai Dai, Daya Guo, Dejian Yang, Deli Chen, Erhang Li, Fangqi Zhou, Fangyun Lin, Fucong Dai, Guangbo Hao, Guanting Chen, Guowei Li, H. Zhang, Hanwei Xu, Hao Li, Haofen Liang, Haoran Wei, Haowei Zhang, Haowen Luo, Haozhe Ji, Honghui Ding, Hongxuan Tang, Huanqi Cao, Huazuo Gao, Hui Qu, Hui Zeng, Jialiang Huang, Jiashi Li, Jiaxin Xu, Jiewen Hu, Jingchang Chen, Jingting Xiang, Jingyang Yuan, Jingyuan Cheng, Jinhua Zhu, Jun Ran, Junguang Jiang, Junjie Qiu, Junlong Li, Junxiao Song, Kai Dong, Kaige Gao, Kang Guan, Kexin Huang, Kexing Zhou, Kezhao Huang, Kuai Yu, Lean Wang, Lecong Zhang, Lei Wang, Liang Zhao, Liangsheng Yin, Lihua Guo, Lingxiao Luo, Linwang Ma, Litong Wang, Liyue Zhang, M. S. Di, M. Y Xu, Mingchuan Zhang, Minghua Zhang, Minghui Tang, Mingxu Zhou, Panpan Huang, Peixin Cong, Peiyi Wang, Qiancheng Wang, Qihao Zhu, Qingyang Li, Qinyu Chen, Qiushi Du, Ruiling Xu, Ruiqi Ge, Ruisong Zhang, Ruizhe Pan, Runji Wang, Runqiu Yin, Runxin Xu, Ruomeng Shen, Ruoyu Zhang, S. H. Liu, Shanghao Lu, Shangyan Zhou, Shanhuang Chen, Shaofei Cai, Shaoyuan Chen, Shengding Hu, Shengyu Liu, Shiqiang Hu, Shirong Ma, Shiyu Wang, Shuiping Yu, Shunfeng Zhou, Shuting Pan, Songyang Zhou, Tao Ni, Tao Yun, Tian Pei, Tian Ye, Tianyuan Yue, Wangding Zeng, Wen Liu, Wenfeng Liang, Wenjie Pang, Wenjing Luo, Wenjun Gao, Wentao Zhang, Xi Gao, Xiangwen Wang, Xiao Bi, Xiaodong Liu, Xiaohan Wang, Xiaokang Chen, Xiaokang Zhang, Xiaotao Nie, Xin Cheng, Xin Liu, Xin Xie, Xingchao Liu, Xingkai Yu, Xingyou Li, Xinyu Yang, Xinyuan Li, Xu Chen, Xuecheng Su, Xuehai Pan, Xuheng Lin, Xuwei Fu, Y. Q. Wang, Yang Zhang, Yanhong Xu, Yanru Ma, Yao Li, Yao Zhao, Yaofeng Sun, Yaohui Wang, Yi Qian, Yi Yu, Yichao Zhang, Yifan Ding, Yifan Shi, Yiliang Xiong, Ying He, Ying Zhou, Yinmin Zhong, Yishi Piao, Yisong Wang, Yixiao Chen, Yixuan Tan, Yixuan Wei, Yiyang Ma, Yiyuan Liu, Yonglun Yang, Yongqiang Guo, Yongtong Wu, Yu Wu, Yuan Cheng, Yuan Ou, Yuanfan Xu, Yuduan Wang, Yue Gong, Yuhan Wu, Yuheng Zou, Yukun Li, Yunfan Xiong, Yuxiang Luo, Yuxiang You, Yuxuan Liu, Yuyang Zhou, Z. F. Wu, Z. Z. Ren, Zehua Zhao, Zehui Ren, Zhangli Sha, Zhe Fu, Zhean Xu, Zhenda Xie, Zhengyan Zhang, Zhewen Hao, Zhibin Gou, Zhicheng Ma, Zhigang Yan, Zhihong Shao, Zhixian Huang, Zhiyu Wu, Zhuoshu Li, Zhuping Zhang, Zian Xu, Zihao Wang, Zihui Gu, Zijia Zhu, Zilin Li, Zipeng Zhang, Ziwei Xie, Ziyi Gao, Zizheng Pan, Zongqing Yao, Bei Feng, Hui Li, J. L. Cai, Jiaqi Ni, Lei Xu, Meng Li, Ning Tian, R. J. Chen, R. L. Jin, S. S. Li, Shuang Zhou, Tianyu Sun, X. Q. Li, Xiangyue Jin, Xiaojin Shen, Xiaosha Chen, Xinnan Song, Xinyi Zhou, Y. X. Zhu, Yanping Huang, Yaohui Li, Yi Zheng, Yuchen Zhu, Yunxian Ma, Zhen Huang, Zhipeng Xu, Zhongyu Zhang, Dongjie Ji, Jian Liang, Jianzhong Guo, Jin Chen, Leyi Xia, Miaojun Wang, Mingming Li, Peng Zhang, Ruyi Chen, Shangmian Sun, Shaoqing Wu, Shengfeng Ye, T. Wang, W. L. Xiao, Wei An, Xianzu Wang, Xiaowen Sun, Xiaoxiang Wang, Ying Tang, Yukun Zha, Zekai Zhang, Zhe Ju, Zhen Zhang, Zihua Qu

- DeepSeek Sparse Attention (from v3.2-Exp) — Verified that it worked across more tasks + scalable with RL
- RL Scaling — Along with SWE, showed “general RL” and “agent RL” (e.g. tool use for Deep Research) could scale w/ RL training. Impressive RL curves
- Synth data for RL — Procedure for 18K environments + 85K prompts for scaling RL
- Worse than Gemini 3 Pro, but equivalent to GPT-5 on agent benchmarks.

## November 2025

### [DeepSeekMath-V2: Towards Self-Verifiable Mathematical Reasoning](https://github.com/deepseek-ai/DeepSeek-Math-V2/blob/main/DeepSeekMath_V2.pdf)
11/27/25 -- Zhihong Shao, Yuxiang Luo, Chengda Lu, Z. Z. Ren, Jiewen Hu, Tian Ye, Zhibin Gou, Shirong Ma, Xiaokang Zhang

### [Qwen3-VL Technical Report](https://arxiv.org/abs/2511.21631)
11/26/25 -- Shuai Bai, Yuxuan Cai, Ruizhe Chen, Keqin Chen, Xionghui Chen, Zesen Cheng, Lianghao Deng, Wei Ding, Chang Gao, Chunjiang Ge, Wenbin Ge, Zhifang Guo, Qidong Huang, Jie Huang, Fei Huang, Binyuan Hui, Shutong Jiang, Zhaohai Li, Mingsheng Li, Mei Li, Kaixin Li, Zicheng Lin, Junyang Lin, Xuejing Liu, Jiawei Liu, Chenglong Liu, Yang Liu, Dayiheng Liu, Shixuan Liu, Dunjie Lu, Ruilin Luo, Chenxu Lv, Rui Men, Lingchen Meng, Xuancheng Ren, Xingzhang Ren, Sibo Song, Yuchong Sun, Jun Tang, Jianhong Tu, Jianqiang Wan, Peng Wang, Pengfei Wang, Qiuyue Wang, Yuxuan Wang, Tianbao Xie, Yiheng Xu, Haiyang Xu, Jin Xu, Zhibo Yang, Mingkun Yang, Jianxin Yang, An Yang, Bowen Yu, Fei Zhang, Hang Zhang, Xi Zhang, Bo Zheng, Humen Zhong, Jingren Zhou, Fan Zhou, Jing Zhou, Yuanzhi Zhu, Ke Zhu

Follows Qwen2-VL architecture with basically just better data. Two changes tho:(1) Core architecture change was “DeepStack” which added the vision representation to *all* layers of the network. The ablation (Table 12) showed a nice +1.5pt bump. (2) They did <u>*not*</u> freeze the SigLIP-2 vision encoder. The resulting “Qwen3-ViT” encoder was better than if they had frozen the vision encoder.

67B + 1T + 1T + 100B data mix with a sequence length up to 262K.

Much broader coverage of vision tasks (STEM Puzzles, VQA, Document QA, OCR, 3D VQA, Spatial QA, Video Understanding, Multi-modal Tool Use, Agent Tool Use). They performed “RL” but did not show how much it actually worked.

### [DR Tulu: Reinforcement Learning with Evolving Rubrics for Deep Research](https://arxiv.org/abs/2511.19399)
11/24/25 -- Rulin Shao, Akari Asai, Shannon Zejiang Shen, Hamish Ivison, Varsha Kishore, Jingming Zhuo, Xinran Zhao, Molly Park, Samuel G. Finlayson, David Sontag, Tyler Murray, Sewon Min, Pradeep Dasigi, Luca Soldaini, Faeze Brahman, Wen-tau Yih, Tongshuang Wu, Luke Zettlemoyer, Yoon Kim, Hannaneh Hajishirzi, Pang Wei Koh

### [RLVE: Scaling Up Reinforcement Learning for Language Models with Adaptive Verifiable Environments](https://arxiv.org/abs/2511.07317)
11/10/25 -- Zhiyuan Zeng, Hamish Ivison, Yiping Wang, Lifan Yuan, Shuyue Stella Li, Zhuorui Ye, Siting Li, Jacqueline He, Runlong Zhou, Tong Chen, Chenyang Zhao, Yulia Tsvetkov, Simon Shaolei Du, Natasha Jaques, Hao Peng, Pang Wei Koh, Hannaneh Hajishirzi

### [Mixed-modal Language Modeling](https://www.youtube.com/watch?v=PdsKNtEofFY)
11/04/25 -- Luke Zettlemoyer

### [Mapping the Jagged Edges of AI with Cognitive Science](https://www.youtube.com/watch?v=EwxpMOJtjNw)
11/04/25 -- Tom Griffiths

### [Mathematical exploration and discovery at scale](https://arxiv.org/abs/2511.02864)
11/03/25 -- Bogdan Georgiev, Javier Gómez-Serrano, Terence Tao, Adam Zsolt Wagner

Terence Tao’s team uses AlphaEvolve to solve a set of 67 difficult math tasks.

### [Are LLMs worth it?](https://www.youtube.com/watch?v=PngHcmMmwWI)
11/03/25 -- Nicholas Carlini

## October 2025

### [The Smol Training Playbook: The Secrets to Building World-Class LLMs](https://huggingface.co/spaces/HuggingFaceTB/smol-training-playbook)
10/30/25 -- Loubna Ben Allal, Lewis Tunstall, Nouamane Tazi, Elie Bakouch, Ed Beeching, Carlos Miguel Patiño, Clémentine Fourrier, Thibaud Frere, Anton Lozhkov, Colin Raffel, Leandro von Werra, Thomas Wolf

### [Remote Labor Index: Measuring AI Automation of Remote Work](https://arxiv.org/abs/2510.26787)
10/30/25 -- Mantas Mazeika, Alice Gatti, Cristina Menghini, Udari Madhushani Sehwag, Shivam Singhal, Yury Orlovskiy, Steven Basart, Manasi Sharma, Denis Peskoff, Elaine Lau, Jaehyuk Lim, Lachlan Carroll, Alice Blair, Vinaya Sivakumar, Sumana Basu, Brad Kenstler, Yuntao Ma, Julian Michael, Xiaoke Li, Oliver Ingebretsen, Aditya Mehta, Jean Mottola, John Teichmann, Kevin Yu, Zaina Shaik, Adam Khoja, Richard Ren, Jason Hausenloy, Long Phan, Ye Htet, Ankit Aich, Tahseen Rabbani, Vivswan Shah, Andriy Novykov, Felix Binder, Kirill Chugunov, Luis Ramirez, Matias Geralnik, Hernán Mesura, Dean Lee, Ed-Yeremai Hernandez Cardona, Annette Diamond, Summer Yue, Alexandr Wang, Bing Liu, Ernesto Hernandez, Dan Hendrycks

Used in Anthropic report. Looks like a pretty nice set of tasks.

### [Parallel Loop Transformer for Efficient Test-Time Computation Scaling](https://arxiv.org/abs/2510.24824)
10/28/25 -- Bohong Wu, Mengzhao Chen, Xiang Luo, Shen Yan, Qifan Yu, Fan Xia, Tianqi Zhang, Hongrui Zhan, Zheng Zhong, Xun Zhou, Siyuan Qiao, Xingyan Bin

### [Relative Scaling Laws for LLMs](https://openreview.net/forum?id=RpX0k5RR6q)
10/28/25 -- William Held, David Hall, Percy Liang, Diyi Yang

Scaling improves abilities, but not equally across model types. Performance gaps can widen on some families of tasks. Looks at QA (MMLU), regional dialect PPL, and AI safety benchmarks. Releases 225 open-weight models to study this.

### [On-Policy Distillation](https://thinkingmachines.ai/blog/on-policy-distillation/)
10/27/25 -- Kevin Lu

Sample rollouts from the student (on-policy) and calculate logprobs based on teacher (distillation). Performs better than RLVR or distillation (SFT on teacher rollouts) alone.

### [ImpossibleBench: Measuring LLMs' Propensity of Exploiting Test Cases](https://openreview.net/forum?id=SeO4vyAj7E)
10/23/25 -- Ziqian Zhong, Aditi Raghunathan, Nicholas Carlini

### [Train for Truth, Keep the Skills: Binary Retrieval-Augmented Reward Mitigates Hallucinations](https://arxiv.org/abs/2510.17733)
10/20/25 -- Tong Chen, Akari Asai, Luke Zettlemoyer, Hannaneh Hajishirzi, Faeze Brahman

Very nice paper on RL for factuality

### [The Art of Scaling Reinforcement Learning Compute for LLMs](https://arxiv.org/abs/2510.13786)
10/15/25 -- Devvrit Khatri, Lovish Madaan, Rishabh Tiwari, Rachit Bansal, Sai Surya Duvvuri, Manzil Zaheer, Inderjit S. Dhillon, David Brandfonbrener, Rishabh Agarwal

### [Training Dynamics Impact Post-Training Quantization Robustness](https://arxiv.org/abs/2510.06213)
10/07/25 -- Albert Catalan-Tatjer, Niccolò Ajroldi, Jonas Geiping

### [Barbarians at the Gate: How AI is Upending Systems Research](https://arxiv.org/abs/2510.06189)
10/07/25 -- Audrey Cheng, Shu Liu, Melissa Pan, Zhifei Li, Bowen Wang, Alex Krentsel, Tian Xia, Mert Cemri, Jongseok Park, Shuo Yang, Jeff Chen, Lakshya Agrawal, Aditya Desai, Jiarong Xing, Koushik Sen, Matei Zaharia, Ion Stoica

Ion’s team applies autoresearch to systems

## September 2025

### [Scaling with Collapse: Efficient and Predictable Training of LLM Families](https://openreview.net/forum?id=3YKeB9R1g9)
09/29/25 -- Shane Bergsma, Bin Claire Zhang, Nolan Dey, Shaheer Muhammad, Gurpreet Gosal, Joel Hestness

All model architectures exist on a *single* scaling curve if you tune it (width, depth, lr, bsz) right! An interesting read

### [Multiplayer Nash Preference Optimization](https://arxiv.org/abs/2509.23102)
09/27/25 -- Fang Wu, Xu Huang, Weihao Xuan, Zhiwei Zhang, Yijia Xiao, Guancheng Wan, Xiaomin Li, Bing Hu, Peng Xia, Jure Leskovec, Yejin Choi

ntroduces MNPO, an RLHF variant that formulates training as an $n$-player game, where the policy *competes* with a population of opponents (regularized to a reference model). So, the policy must learn to beat older versions of itself. Importantly, *the* $n$ *models cannot see each others’ responses.* So, it’s not like they are play a multi-turn adversarial game with each-other.

### [Kimi-Dev: Agentless Training as Skill Prior for SWE-agents](https://openreview.net/forum?id=tYppHuGhxJ)
09/27/25 -- Zonghan Yang, Shengjie Wang, Kelin Fu, Wenyang He, Weimin Xiong, Yibo Liu, Yibo Miao, Bofei Gao, Yejie Wang, Yingwei Ma, Yanhao Li, Yue Liu, Zhenxing Hu, Kaitai Zhang, Shuyi Wang, Huarong Chen, Flood Sung, Yang Liu, Yang Gao, Zhilin Yang, Tianyu Liu

A SWE midtrain+SFT+RL+SFT recipe which achieves 60.4% SWE Bench Verified (SOTA is ~77%, K2-Think is 71.3%). Details are really interesting. Started from Qwen 2.5 72B. Key innovations: 150B token midtraining: scraped PRs + SWE Gym trajectories. SWE-bench-extra trajs + R1 synth data. Working RL on a “BugFixer” and “TestWriter” dataset. **Midtraining data seemed like the biggest source of improvement (Figure 5).** No open data, only model.

### [Pre-training under infinite compute](https://arxiv.org/abs/2509.14786)
09/18/25 -- Konwoo Kim, Suhas Kotha, Percy Liang, Tatsunori Hashimoto

A better data-constrained scaling recipe (for very large num. epochs). Outperforms baseline method by 5x data efficiency.

## August 2025

### [BeyondWeb: Lessons from Scaling Synthetic Data for Trillion-scale Pretraining](https://arxiv.org/abs/2508.10975)
08/14/25 -- DatologyAI, Pratyush Maini, Vineeth Dorna, Parth Doshi, Aldo Carranza, Fan Pan, Jack Urbanek, Paul Burstein, Alex Fang, Alvin Deng, Amro Abbas, Brett Larsen, Cody Blakeney, Charvi Bannur, Christina Baek, Darren Teh, David Schwab, Haakon Mongstad, Haoli Yin, Josh Wills, Kaleigh Mentzer, Luke Merrick, Ricardo Monti, Rishabh Adiga, Siddharth Joshi, Spandan Das, Zhengping Wang, Bogdan Gaza, Ari Morcos, Matthew Leavitt

## June 2025

### [SWE-agent/mini-swe-agent](https://github.com/SWE-agent/mini-swe-agent)
06/28/25 -- John Yang, Carlos E. Jimenez, Alexander Wettig, Kilian Lieret, Shunyu Yao, Karthik R. Narasimhan, Ofir Press

### [AlphaEvolve: A coding agent for scientific and algorithmic discovery](https://arxiv.org/abs/2506.13131)
06/16/25 -- Alexander Novikov, Ngân Vũ, Marvin Eisenberger, Emilien Dupont, Po-Sen Huang, Adam Zsolt Wagner, Sergey Shirobokov, Borislav Kozlovskii, Francisco J. R. Ruiz, Abbas Mehrabian, M. Pawan Kumar, Abigail See, Swarat Chaudhuri, George Holland, Alex Davies, Sebastian Nowozin, Pushmeet Kohli, Matej Balog

### [τ2-Bench: Evaluating Conversational Agents in a Dual-Control Environment](https://arxiv.org/abs/2506.07982)
06/09/25 -- Victor Barres, Honghua Dong, Soham Ray, Xujie Si, Karthik Narasimhan

### [Why Gradients Rapidly Increase Near the End of Training](https://arxiv.org/abs/2506.02285)
06/02/25 -- Aaron Defazio

From [Rosinality](<https://x.com/rosinality/status/2009544038547140848>): In the equilibrium stage weight decay can dominate the optimization dynamics. We can counter this using a scalar multiplier which is not affected by the weight decay. Maybe this could be a continuation of the previous studies that suggested weight decay scheduling. ([arxiv.org/abs/2512.08217](<https://arxiv.org/abs/2512.08217>))

## May 2025

### [DataRater: Meta-Learned Dataset Curation](https://arxiv.org/abs/2505.17895)
05/23/25 -- Dan A. Calian, Gregory Farquhar, Iurii Kemaev, Luisa M. Zintgraf, Matteo Hessel, Jeremy Shar, Junhyuk Oh, András György, Tom Schaul, Jeffrey Dean, Hado van Hasselt, David Silver

Use metagrads to perform data *filtering*. They show toy results by synthetically corrupting text and show DataRater filters out the text. Then, they show results on The Pile (learns 75% filtered), C4/noclean (learns 50% filter) and C4 (learns 10% filter). DataRater learned to avoid high entropy texts (lists, tables, SSH keys, all-caps text) and text errors (incorrect encodings, OCR errors, large blocks of whitespace)

### [Do Language Models Use Their Depth Efficiently?](https://arxiv.org/abs/2505.13898)
05/20/25 -- Róbert Csordás, Christopher D. Manning, Christopher Potts

From [Rosinality](<https://x.com/rosinality/status/2019649160400777467>): Depth utilization in transformers. Like the old hypothesis on resnets it would be closer to an ensemble of layers (and a stretched version of shallower networks). Could this be resolved with architectural modifications? Maybe post-norm could be helpful for this, but at the same time it is hard to believe it alone can resolve the issue.

### [Terminal-Bench](https://www.tbench.ai/)
05/19/25 -- Mike Merrill, Alex Shaw, Chris Rytting, Ludwig Schmidt, Andy Konwinski

### [Creating General User Models from Computer Use](https://arxiv.org/abs/2505.10831)
05/16/25 -- Omar Shaikh, Shardul Sapkota, Shan Rizvi, Eric Horvitz, Joon Sung Park, Diyi Yang, Michael S. Bernstein

### [Introducing HealthBench](https://openai.com/index/healthbench/)
05/12/25 -- Rahul K. Arora, Jason Wei, Rebecca Soskin Hicks, Preston Bowman, Joaquin Quiñonero Candela, Foivos Tsimpourlas, Michael Sharman, Meghan Shah, Andrea Vallone, Alex Beutel, Johannes Heidecke, Karan Singhal

### [LLMs Get Lost In Multi-Turn Conversation](https://openreview.net/forum?id=VKGTGGcwl6)
05/09/25 -- Philippe Laban, Hiroaki Hayashi, Yingbo Zhou, Jennifer Neville

In over 200K user simulations, LLMs *fail to recover from a single failure*.

### [When Bad Data Leads to Good Models](https://arxiv.org/abs/2505.04741)
05/07/25 -- Kenneth Li, Yida Chen, Fernanda Viégas, Martin Wattenberg

### [Absolute Zero: Reinforced Self-play Reasoning with Zero Data](https://arxiv.org/abs/2505.03335)
05/06/25 -- Andrew Zhao, Yiran Wu, Yang Yue, Tong Wu, Quentin Xu, Matthieu Lin, Shenzhi Wang, Qingyun Wu, Zilong Zheng, Gao Huang

### [How To Scale](https://howtoscalenn.github.io)
05/02/25 -- Seunghyun Seo

## April 2025

### [SWE-smith: Scaling Data for Software Engineering Agents](https://arxiv.org/abs/2504.21798)
04/30/25 -- John Yang, Kilian Lieret, Carlos E. Jimenez, Alexander Wettig, Kabir Khandpur, Yanzhe Zhang, Binyuan Hui, Ofir Press, Ludwig Schmidt, Diyi Yang

### [Perception Encoder: The best visual embeddings are not at the output of the network](https://arxiv.org/abs/2504.13181)
04/17/25 -- Daniel Bolya, Po-Yao Huang, Peize Sun, Jang Hyun Cho, Andrea Madotto, Chen Wei, Tengyu Ma, Jiale Zhi, Jathushan Rajasegaran, Hanoona Rasheed, Junke Wang, Marco Monteiro, Hu Xu, Shiyu Dong, Nikhila Ravi, Daniel Li, Piotr Dollár, Christoph Feichtenhofer

### [The Second Half](https://ysymyth.github.io/The-Second-Half/)
04/10/25 -- Shunyu Yao

### [Efficient Reinforcement Finetuning via Adaptive Curriculum Learning](https://arxiv.org/abs/2504.05520)
04/07/25 -- Taiwei Shi, Yiyang Wu, Linxin Song, Tianyi Zhou, Jieyu Zhao

## March 2025

### [DAPO: An Open-Source LLM Reinforcement Learning System at Scale](https://arxiv.org/abs/2503.14476)
03/18/25 -- Qiying Yu, Zheng Zhang, Ruofei Zhu, Yufeng Yuan, Xiaochen Zuo, Yu Yue, Weinan Dai, Tiantian Fan, Gaohong Liu, Lingjun Liu, Xin Liu, Haibin Lin, Zhiqi Lin, Bole Ma, Guangming Sheng, Yuxuan Tong, Chi Zhang, Mofan Zhang, Wang Zhang, Hang Zhu, Jinhua Zhu, Jiaze Chen, Jiangjie Chen, Chengyi Wang, Hongli Yu, Yuxuan Song, Xiangpeng Wei, Hao Zhou, Jingjing Liu, Wei-Ying Ma, Ya-Qin Zhang, Lin Yan, Mu Qiao, Yonghui Wu, Mingxuan Wang

### [Optimizing ML Training with Metagradient Descent](https://arxiv.org/abs/2503.13751)
03/17/25 -- Logan Engstrom, Andrew Ilyas, Benjamin Chen, Axel Feldmann, William Moses, Aleksander Madry

Aleksandr Madry paper 1.5 years ago about data selection via backpropagating through to the dataset. Show examples on CLIP, SFT data selection (LESS), data poisoning

## February 2025

### [deepseek-ai/FlashMLA](https://github.com/deepseek-ai/FlashMLA)
02/21/25 -- DeepSeek-AI

### [deepseek-ai/DeepEP](https://github.com/deepseek-ai/DeepEP)
02/17/25 -- DeepSeek-AI

## December 2024

### [Gated Delta Networks: Improving Mamba2 with Delta Rule](https://arxiv.org/abs/2412.06464)
12/09/24 -- Songlin Yang, Jan Kautz, Ali Hatamizadeh

## July 2024

### [Consent in Crisis: The Rapid Decline of the AI Data Commons](https://arxiv.org/abs/2407.14933)
07/20/24 -- Shayne Longpre, Robert Mahari, Ariel Lee, Campbell Lund, Hamidah Oderinwale, William Brannon, Nayan Saxena, Naana Obeng-Marnu, Tobin South, Cole Hunter, Kevin Klyman, Christopher Klamm, Hailey Schoelkopf, Nikhil Singh, Manuel Cherep, Ahmad Anis, An Dinh, Caroline Chitongo, Da Yin, Damien Sileo, Deividas Mataciunas, Diganta Misra, Emad Alghamdi, Enrico Shippole, Jianguo Zhang, Joanna Materzynska, Kun Qian, Kush Tiwary, Lester Miranda, Manan Dey, Minnie Liang, Mohammed Hamdy, Niklas Muennighoff, Seonghyeon Ye, Seungone Kim, Shrestha Mohanty, Vipul Gupta, Vivek Sharma, Vu Minh Chien, Xuhui Zhou, Yizhi Li, Caiming Xiong, Luis Villa, Stella Biderman, Hanlin Li, Daphne Ippolito, Sara Hooker, Jad Kabbara, Sandy Pentland

### [Mixture of A Million Experts](https://arxiv.org/abs/2407.04153)
07/04/24 -- Xu Owen He

## June 2024

### [KellerJordan/modded-nanogpt](https://github.com/KellerJordan/modded-nanogpt)
06/01/24 -- Keller Jordan

### [SITUATIONAL AWARENESS](https://situational-awareness.ai/)
06/24 -- Leopold Aschenbrenner

## May 2024

### [Preference Learning Algorithms Do Not Learn Preference Rankings](https://arxiv.org/abs/2405.19534)
05/29/24 -- Angelica Chen, Sadhika Malladi, Lily H. Zhang, Xinyi Chen, Qiuyi Zhang, Rajesh Ranganath, Kyunghyun Cho

A **great read** on how DPO’ed models are bad at being reward models

### [The Road Less Scheduled](https://arxiv.org/abs/2405.15682)
05/24/24 -- Aaron Defazio, Xingyu Alice Yang, Harsh Mehta, Konstantin Mishchenko, Ahmed Khaled, Ashok Cutkosky

### [What is Your Data Worth to GPT? LLM-Scale Data Valuation with Influence Functions](https://arxiv.org/abs/2405.13954)
05/22/24 -- Sang Keun Choe, Hwijeen Ahn, Juhan Bae, Kewen Zhao, Minsoo Kang, Youngseog Chung, Adithya Pratapa, Willie Neiswanger, Emma Strubell, Teruko Mitamura, Jeff Schneider, Eduard Hovy, Roger Grosse, Eric Xing

### [You Only Cache Once: Decoder-Decoder Architectures for Language Models](https://arxiv.org/abs/2405.05254)
05/08/24 -- Yutao Sun, Li Dong, Yi Zhu, Shaohan Huang, Wenhui Wang, Shuming Ma, Quanlu Zhang, Jianyong Wang, Furu Wei

Precursor to DeepSeek V4.1

## February 2024

### [StarCoder 2 and The Stack v2: The Next Generation](https://arxiv.org/abs/2402.19173)
02/29/24 -- Anton Lozhkov, Raymond Li, Loubna Ben Allal, Federico Cassano, Joel Lamy-Poirier, Nouamane Tazi, Ao Tang, Dmytro Pykhtar, Jiawei Liu, Yuxiang Wei, Tianyang Liu, Max Tian, Denis Kocetkov, Arthur Zucker, Younes Belkada, Zijian Wang, Qian Liu, Dmitry Abulkhanov, Indraneil Paul, Zhuang Li, Wen-Ding Li, Megan Risdal, Jia Li, Jian Zhu, Terry Yue Zhuo, Evgenii Zheltonozhskii, Nii Osae Osae Dade, Wenhao Yu, Lucas Krauß, Naman Jain, Yixuan Su, Xuanli He, Manan Dey, Edoardo Abati, Yekun Chai, Niklas Muennighoff, Xiangru Tang, Muhtasham Oblokulov, Christopher Akiki, Marc Marone, Chenghao Mou, Mayank Mishra, Alex Gu, Binyuan Hui, Tri Dao, Armel Zebaze, Olivier Dehaene, Nicolas Patry, Canwen Xu, Julian McAuley, Han Hu, Torsten Scholak, Sebastien Paquet, Jennifer Robinson, Carolyn Jane Anderson, Nicolas Chapados, Mostofa Patwary, Nima Tajbakhsh, Yacine Jernite, Carlos Muñoz Ferrandis, Lingming Zhang, Sean Hughes, Thomas Wolf, Arjun Guha, Leandro von Werra, Harm de Vries

## November 2023

### [DiLoCo: Distributed Low-Communication Training of Language Models](https://arxiv.org/abs/2311.08105)
11/14/23 -- Arthur Douillard, Qixuan Feng, Andrei A. Rusu, Rachita Chhaparia, Yani Donchev, Adhiguna Kuncoro, Marc'Aurelio Ranzato, Arthur Szlam, Jiajun Shen

Distributed model training using AdamW as inner optimizer, Nesterov momentum as outer optimizer

## July 2023

### [Rogue Scores](https://aclanthology.org/2023.acl-long.107/)
07/23 -- Max Grusky

## June 2023

### [OBELICS: An Open Web-Scale Filtered Dataset of Interleaved Image-Text Documents](https://arxiv.org/abs/2306.16527)
06/21/23 -- Hugo Laurençon, Lucile Saulnier, Léo Tronchon, Stas Bekman, Amanpreet Singh, Anton Lozhkov, Thomas Wang, Siddharth Karamcheti, Alexander M. Rush, Douwe Kiela, Matthieu Cord, Victor Sanh

Underrated dataset on interleaved text-image pretraining

## May 2023

### [A Pretrainer's Guide to Training Data: Measuring the Effects of Data Age, Domain Coverage, Quality, & Toxicity](https://arxiv.org/abs/2305.13169)
05/22/23 -- Shayne Longpre, Gregory Yauney, Emily Reif, Katherine Lee, Adam Roberts, Barret Zoph, Denny Zhou, Jason Wei, Kevin Robinson, David Mimno, Daphne Ippolito

### [DoReMi: Optimizing Data Mixtures Speeds Up Language Model Pretraining](https://arxiv.org/abs/2305.10429)
05/17/23 -- Sang Michael Xie, Hieu Pham, Xuanyi Dong, Nan Du, Hanxiao Liu, Yifeng Lu, Percy Liang, Quoc V. Le, Tengyu Ma, Adams Wei Yu

## April 2023

### [A Theory on Adam Instability in Large-Scale Machine Learning](https://arxiv.org/abs/2304.09871)
04/19/23 -- Igor Molybog, Peter Albert, Moya Chen, Zachary DeVito, David Esiobu, Naman Goyal, Punit Singh Koura, Sharan Narang, Andrew Poulton, Ruan Silva, Binh Tang, Diana Liskovich, Puxin Xu, Yuchen Zhang, Melanie Kambadur, Stephen Roller, Susan Zhang

## January 2023

### [Does progress on ImageNet transfer to real-world datasets?](https://arxiv.org/abs/2301.04644)
01/11/23 -- Alex Fang, Simon Kornblith, Ludwig Schmidt

## November 2022

### [Fast Inference from Transformers via Speculative Decoding](https://arxiv.org/abs/2211.17192)
11/30/22 -- Yaniv Leviathan, Matan Kalman, Yossi Matias

### [General Intelligence Requires Rethinking Exploration](https://arxiv.org/abs/2211.07819)
11/15/22 -- Minqi Jiang, Tim Rocktäschel, Edward Grefenstette

## May 2022

### [Scaling Laws and Interpretability of Learning from Repeated Data](https://arxiv.org/abs/2205.10487)
05/21/22 -- Danny Hernandez, Tom Brown, Tom Conerly, Nova DasSarma, Dawn Drain, Sheer El-Showk, Nelson Elhage, Zac Hatfield-Dodds, Tom Henighan, Tristan Hume, Scott Johnston, Ben Mann, Chris Olah, Catherine Olsson, Dario Amodei, Nicholas Joseph, Jared Kaplan, Sam McCandlish

## December 2021

### [Scaling Language Models: Methods, Analysis & Insights from Training Gopher](https://arxiv.org/abs/2112.11446)
12/08/21 -- Jack W. Rae, Sebastian Borgeaud, Trevor Cai, Katie Millican, Jordan Hoffmann, Francis Song, John Aslanides, Sarah Henderson, Roman Ring, Susannah Young, Eliza Rutherford, Tom Hennigan, Jacob Menick, Albin Cassirer, Richard Powell, George van den Driessche, Lisa Anne Hendricks, Maribeth Rauh, Po-Sen Huang, Amelia Glaese, Johannes Welbl, Sumanth Dathathri, Saffron Huang, Jonathan Uesato, John Mellor, Irina Higgins, Antonia Creswell, Nat McAleese, Amy Wu, Erich Elsen, Siddhant Jayakumar, Elena Buchatskaya, David Budden, Esme Sutherland, Karen Simonyan, Michela Paganini, Laurent Sifre, Lena Martens, Xiang Lorraine Li, Adhiguna Kuncoro, Aida Nematzadeh, Elena Gribovskaya, Domenic Donato, Angeliki Lazaridou, Arthur Mensch, Jean-Baptiste Lespiau, Maria Tsimpoukelli, Nikolai Grigorev, Doug Fritz, Thibault Sottiaux, Mantas Pajarskas, Toby Pohlen, Zhitao Gong, Daniel Toyama, Cyprien de Masson d'Autume, Yujia Li, Tayfun Terzi, Vladimir Mikulik, Igor Babuschkin, Aidan Clark, Diego de Las Casas, Aurelia Guy, Chris Jones, James Bradbury, Matthew Johnson, Blake Hechtman, Laura Weidinger, Iason Gabriel, William Isaac, Ed Lockhart, Simon Osindero, Laura Rimell, Chris Dyer, Oriol Vinyals, Kareem Ayoub, Jeff Stanway, Lorrayne Bennett, Demis Hassabis, Koray Kavukcuoglu, Geoffrey Irving

## October 2021

### [Modeling Through](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3939211)
10/08/21 -- Ryan Calo

Ryan Calo argues that policymakers should simulate the outcomes of policies with AI (more-so than what is currently done through simulation). He explores benefits and downsides of doing this.

## July 2021

### [Deduplicating Training Data Makes Language Models Better](https://arxiv.org/abs/2107.06499)
07/14/21 -- Katherine Lee, Daphne Ippolito, Andrew Nystrom, Chiyuan Zhang, Douglas Eck, Chris Callison-Burch, Nicholas Carlini

## February 2021

### [Do Transformer Modifications Transfer Across Implementations and Applications?](https://arxiv.org/abs/2102.11972)
02/23/21 -- Sharan Narang, Hyung Won Chung, Yi Tay, William Fedus, Thibault Fevry, Michael Matena, Karishma Malkan, Noah Fiedel, Noam Shazeer, Zhenzhong Lan, Yanqi Zhou, Wei Li, Nan Ding, Jake Marcus, Adam Roberts, Colin Raffel

### [MAUVE: Measuring the Gap Between Neural Text and Human Text using Divergence Frontiers](https://arxiv.org/abs/2102.01454)
02/02/21 -- Krishna Pillutla, Swabha Swayamdipta, Rowan Zellers, John Thickstun, Sean Welleck, Yejin Choi, Zaid Harchaoui

Worth taking another given the recent attention in rethinking pretraining eval

## 2021

### [RobustBench](https://robustbench.github.io/)
2021 -- Francesco Croce, Maksym Andriushchenko, Vikash Sehwag, Edoardo Debenedetti, Nicolas Flammarion, Mung Chiang, Prateek Mittal, Matthias Hein

Adversarial robustness is still not solved (for CIFAR-10 with ResNet)!! Best method gets 93% acc on CIFAR, but 73% on the adversarial attack.

## September 2020

### [More on linear regression: Capital asset pricing models](https://heiner.ai/blog/2020/09/08/more-linear-regression-capm.html)
09/08/20 -- Heinrich Küttler

Another nice break from the usual programming.

## July 2020

### [Descending through a Crowded Valley - Benchmarking Deep Learning Optimizers](https://arxiv.org/abs/2007.01547)
07/03/20 -- Robin M. Schmidt, Frank Schneider, Philipp Hennig

Old paper where they try 100s of optimizers to see if any are better than Adam

### [Measuring Robustness to Natural Distribution Shifts in Image Classification](https://arxiv.org/abs/2007.00644)
07/01/20 -- Rohan Taori, Achal Dave, Vaishaal Shankar, Nicholas Carlini, Benjamin Recht, Ludwig Schmidt

## March 2020

### [Zoom In: An Introduction to Circuits](https://distill.pub/2020/circuits/zoom-in/)
03/10/20 -- Chris Olah, Nick Cammarata, Ludwig Schubert, Gabriel Goh, Michael Petrov, Shan Carter

### [Approximating KL Divergence](http://joschu.net/blog/kl-approx.html)
03/07/20 -- John Schulman

Many KL divergence implementations are based on this MC approximation from John Schulman

## January 2020

### [An Opinionated Guide to ML Research](http://joschu.net/blog/opinionated-guide-ml-research.html)
01/24/20 -- John Schulman

## December 2019

### [Leveraging Procedural Generation to Benchmark Reinforcement Learning](https://arxiv.org/abs/1912.01588)
12/03/19 -- Karl Cobbe, Christopher Hesse, Jacob Hilton, John Schulman

## July 2019

### [Which Algorithmic Choices Matter at Which Batch Sizes? Insights From a Noisy Quadratic Model](https://arxiv.org/abs/1907.04164)
07/09/19 -- Guodong Zhang, Lala Li, Zachary Nado, James Martens, Sushant Sachdeva, George E. Dahl, Christopher J. Shallue, Roger Grosse

Simple quadratic models give a nice setting for studying how convex optimization connects to deep learning

## May 2019

### [Deep Counterfactual Regret Minimization](https://proceedings.mlr.press/v97/brown19b.html)
05/24/19 -- Noam Brown, Adam Lerer, Sam Gross, Tuomas Sandholm

Instead of maximizing reward of actions (for games), minimize the regret of your action. This is because you care about the *least hackable policy given a strong opponent policy*, since we are trying to estimate the Nash equilibrium (where both players would be harmed by deviating off policy to exploit the other’s policy). Noam Brown applies deep learning to the problem.

*Wouldn’t it be nice to have a mini version of multi-agent swarms? Or simply of a game-like setting*

## April 2018

### [Taskonomy: Disentangling Task Transfer Learning](https://arxiv.org/abs/1804.08328)
04/23/18 -- Amir Zamir, Alexander Sax, William Shen, Leonidas Guibas, Jitendra Malik, Silvio Savarese

## December 2017

### [Mastering Chess and Shogi by Self-Play with a General Reinforcement Learning Algorithm](https://arxiv.org/abs/1712.01815)
12/05/17 -- David Silver, Thomas Hubert, Julian Schrittwieser, Ioannis Antonoglou, Matthew Lai, Arthur Guez, Marc Lanctot, Laurent Sifre, Dharshan Kumaran, Thore Graepel, Timothy Lillicrap, Karen Simonyan, Demis Hassabis

### [Deep Learning Scaling is Predictable, Empirically](https://arxiv.org/abs/1712.00409)
12/01/17 -- Joel Hestness, Sharan Narang, Newsha Ardalani, Gregory Diamos, Heewoo Jun, Hassan Kianinejad, Md. Mostofa Ali Patwary, Yang Yang, Yanqi Zhou

An ahead-of-its-time scaling law which argued for 100x+ larger models by extrapolating scaling laws

## October 2017

### [Mastering the game of Go without human knowledge](https://www.nature.com/articles/nature24270)
10/19/17 -- David Silver, Julian Schrittwieser, Karen Simonyan, Ioannis Antonoglou, Aja Huang, Arthur Guez, Thomas Hubert, Lucas Baker, Matthew Lai, Adrian Bolton, Yutian Chen, Timothy Lillicrap, Fan Hui, Laurent Sifre, George van den Driessche, Thore Graepel, Demis Hassabis

### [Rainbow: Combining Improvements in Deep Reinforcement Learning](https://arxiv.org/abs/1710.02298)
10/06/17 -- Matteo Hessel, Joseph Modayil, Hado van Hasselt, Tom Schaul, Georg Ostrovski, Will Dabney, Dan Horgan, Bilal Piot, Mohammad Azar, David Silver

## July 2017

### [Teacher-Student Curriculum Learning](https://arxiv.org/abs/1707.00183)
07/01/17 -- Tambet Matiisen, Avital Oliver, Taco Cohen, John Schulman

## May 2017

### [Variational Inference: Foundations and Innovations](https://www.youtube.com/watch?v=Dv86zdWjJKQ)
05/01/17 -- David Blei

## April 2017

### [Automated Curriculum Learning for Neural Networks](https://arxiv.org/abs/1704.03003)
04/10/17 -- Alex Graves, Marc G. Bellemare, Jacob Menick, Remi Munos, Koray Kavukcuoglu

## November 2016

### [Understanding deep learning requires rethinking generalization](https://arxiv.org/abs/1611.03530)
11/10/16 -- Chiyuan Zhang, Samy Bengio, Moritz Hardt, Benjamin Recht, Oriol Vinyals

## February 2015

### [Gradient-based Hyperparameter Optimization through Reversible Learning](https://arxiv.org/abs/1502.03492)
02/11/15 -- Dougal Maclaurin, David Duvenaud, Ryan P. Adams

A classic paper on data attribution

## December 2014

### [Error Bars Considered Harmful: Exploring Alternate Encodings for Mean and Error](https://pmc.ncbi.nlm.nih.gov/articles/PMC6214189/)
12/14 -- Michael Correll, Michael Gleicher

An old read on data visualization

## December 2013

### [Intriguing properties of neural networks](https://arxiv.org/abs/1312.6199)
12/21/13 -- Christian Szegedy, Wojciech Zaremba, Ilya Sutskever, Joan Bruna, Dumitru Erhan, Ian Goodfellow, Rob Fergus

### [Playing Atari with Deep Reinforcement Learning](https://arxiv.org/abs/1312.5602)
12/19/13 -- Volodymyr Mnih, Koray Kavukcuoglu, David Silver, Alex Graves, Ioannis Antonoglou, Daan Wierstra, Martin Riedmiller

## February 2013

### [The Tail at Scale](https://dl.acm.org/doi/pdf/10.1145/2408776.2408794)
02/13 -- Jeffrey Dean, Luiz André Barroso

## June 2010

### [Posterior Regularization for Structured Latent Variable Models](https://jmlr.org/papers/v11/ganchev10a.html)
06/10 -- Kuzman Ganchev, João Graça, Jennifer Gillenwater, Ben Taskar

A nice read on baking posterior regularization into a training objective. They use POS tagging as an application.

## December 2009

### [Reading Tea Leaves: How Humans Interpret Topic Models](https://proceedings.neurips.cc/paper/2009/hash/f92586a25bb3145facd64ab20fd554ff-Abstract.html)
12/09 -- Jonathan Chang, Jordan Boyd-Graber, Sean Gerrish, Chong Wang, David M. Blei

Interpretability has been struggling with causality for a long, long time.

## March 2009

### [The Unreasonable Effectiveness of Data](https://static.googleusercontent.com/media/research.google.com/en//pubs/archive/35179.pdf)
03/24/09 -- Alon Halevy, Peter Norvig, Fernando Pereira
