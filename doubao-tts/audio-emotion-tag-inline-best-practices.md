# 音频情感标签（Inline Tag）最佳实践

> 来源：[https://docs.volcengine.com/docs/doubao-voice/audio-emotion-tag-inline-best-practices?lang=zh](https://docs.volcengine.com/docs/doubao-voice/audio-emotion-tag-inline-best-practices?lang=zh)
> 原文：[https://docs.volcengine.com/docs/zh/doubao-voice/audio-emotion-tag-inline-best-practices.md](https://docs.volcengine.com/docs/zh/doubao-voice/audio-emotion-tag-inline-best-practices.md)
> 本地快照由 `scripts/sync_seed_docs.py` 生成；正文保留官方原文，仅修正网页相对链接。

**说明：** 本文介绍豆包语音合成模型的音频标签（Inline Tag）能力

通过在待合成文本（text 参数）中直接嵌入情感与拟声标签，即可控制语音的情绪表达，或在指定位置插入笑声、叹息等非言语人声，无需调整复杂的音频参数，即可生成更具表现力的语音。

本文提供标签清单、使用示例与落地建议，供接入参考。

> **注意**

1. > 不同链路支持的音频标签数量存在差异，需严格按集合内写法传入，**超出范围的标签不生效**；

   1. > 单向流式接口

      1. > fidelity_boost=false ，支持全部82个标签；

      2. > fidelity_boost=true ，仅支持36个闭集合标签；

   2. > 双向流式接口，仅支持36个闭集合标签，若传入该链路不支持的标签，标签不会生效，合成音频不会有对应效果；

2. > 在对应接口下，传入以下列表中给到的**中文或英文标签**均会生效。

3. > SSML输入模式和音频标签模式互斥，SSML模式下不支持使用音频标签。

4. > **音频标签解析默认开启**，如果文本中有Markdown 链接等语法与音频标签冲突，可根据需要传入参数**关闭解析（enable_inline_tag: false）**。

# **一、单向流式接口支持标签范围**

注意：在单向流式接口下标签范围取决于 fidelity_boost 的入参，不同入参支持的标签范围不同。

## **1.1 当 fidelity_boost=false 时，支持82个情感标签**

* ### **支持情绪和基础属性控制类型：54个**

作用：调整后续文本的情绪与表达态度，包括开心、伤心、安抚、讽刺，以及边笑边说、边哭边说等状态。调整后续文本的音高、音量、语速、节奏与发声方式，以及疲惫、气促、声音颤抖等发声状态。

|**英文标签（1\-14）**  |**对应中文标签** |**英文标签（15\-28）**  |**对应中文标签** |**英文标签（29\-41）**  |**对应中文标签** |**英文标签（42\-54）**  |**对应中文标签** |
|---|---|---|---|---|---|---|---|
|[happy] |[开心] |[commanding] |[命令] |[indifferent] |[冷漠] |[whispering] |[耳语] |
|[excited] |[兴奋] |[pleading] |[恳求] |[very low pitch] |[音高很低] |[soft] |[轻柔发声] |
|[bored] |[无聊] |[reassuring] |[安抚] |[low pitch] |[音高低] |[shouting] |[大喊] |
|[sad] |[伤心] |[sarcastic] |[讽刺] |[high pitch] |[音高高] |[muttering] |[咕哝] |
|[distressed] |[心理痛苦] |[laughing] |[边笑边说] |[very high pitch] |[音高很高] |[weak] |[无力] |
|[angry] |[生气] |[crying] |[边哭边说] |[very slow] |[语速很慢] |[tired] |[疲惫] |
|[nervous] |[紧张] |[disappointed] |[失望] |[slow] |[慢速] |[in pain] |[疼痛中说话] |
|[fearful] |[恐惧] |[hopeless] |[无望] |[fast] |[快速] |[panting] |[边喘气边说] |
|[panicked] |[恐慌] |[desperate] |[急切无助] |[very fast] |[语速很快] |[trembling] |[声音颤抖] |
|[surprised] |[惊讶] |[frustrated] |[挫败] |[very quiet] |[极低音量] |[stammering] |[结巴] |
|[disgusted] |[厌恶] |[worried] |[担心] |[quiet] |[低音量] |[sympathetic] |[同情] |
|[curious] |[好奇] |[embarrassed] |[尴尬] |[loud] |[高音量] |[serious] |[严肃] |
|[puzzled] |[疑惑] |[guilty] |[愧疚] |[very loud] |[极高音量] |[hurried] |[急促] |
|[confident] |[自信] |[thoughtful] |[若有所思] | | | | |

* ### **副语言类型：28个**

作用：在标签位置插入笑声、哭声、呼吸、咳嗽等非言语人声。

|英文标签（1\-14） |对应中文标签 |英文标签（15\-28） |对应中文标签 |
|---|---|---|---|
|[laughs] |[笑声] |[sighs] |[叹气] |
|[chuckles] |[轻笑] |[pants] |[喘息] |
|[giggles] |[咯咯笑] |[wheezing] |[喘鸣] |
|[whimpers] |[呜咽] |[clears throat] |[清嗓] |
|[cries] |[哭声] |[coughs] |[咳嗽] |
|[sobs] |[抽泣] |[grunts] |[闷哼] |
|[wails] |[嚎哭] |[groans] |[呻吟] |
|[screams] |[尖叫] |[sniffs] |[抽鼻子] |
|[scoffs] |[轻蔑哼声] |[sneezes] |[打喷嚏] |
|[inhales] |[吸气] |[smacks lips] |[咂嘴] |
|[inhales deeply] |[深吸气] |[clicks tongue] |[啧舌] |
|[gasps] |[倒吸气] |[yawns] |[打哈欠] |
|[exhales] |[呼气] |[laughing hysterically] |[失控狂笑] |
|[exhales sharply] |[急促呼气] |[swallows] |[吞咽] |

## **1.2 当 fidelity_boost=true 时，支持36个情感标签**

* ### **支持情绪和基础属性控制类型：19个**

|<br>**英文标签 (1\-10)**<br> |<br>**对应中文标签**<br> |<br>**英文标签 (11\-19)**<br> |<br>**对应中文标签**<br> |
|---|---|---|---|
|[happy] |[开心] |[frustrated] |[懊恼] |
|[excited] |[兴奋] |[sarcastic] |[讽刺] |
|[sad] |[伤心] |[stammering] |[结巴] |
|[angry] |[生气] |[whispering] |[耳语] |
|[nervous] |[紧张] |[shouting] |[大喊] |
|[fearful] |[害怕] |[muttering] |[嘟囔] |
|[panicked] |[惊慌] |[tired] |[疲惫] |
|[surprised] |[惊讶] |[crying] |[哭着说] |
|[disgusted] |[厌恶] |[trembling] |[声音发抖] |
|[desperate] |[急切] | | |

* ### **副语言类型：17个**

|<br>**英文标签 (1\-9)**<br> |<br>**对应中文标签**<br> |<br>**英文标签 (10\-17)**<br> |<br>**对应中文标签**<br> |
|---|---|---|---|
|[laughs] |[笑声] |[pants] |[急喘] |
|[chuckles] |[轻笑] |[wheezing] |[喘鸣声] |
|[giggles] |[咯咯笑] |[clears throat] |[清嗓子] |
|[sobs] |[抽泣] |[coughs] |[咳嗽声] |
|[scoffs] |[嗤笑] |[groans] |[痛哼] |
|[inhales deeply] |[深吸气] |[sniffs] |[吸鼻子] |
|[gasps] |[倒吸气] |[sneezes] |[喷嚏声] |
|[exhales sharply] |[急呼气] |[yawns] |[打哈欠] |
|[sighs] |[叹气] | | |

# **二、双向流式接口支持标签范围**

* ### **支持情绪和基础属性控制类型：19个**

|<br>**英文标签 (1\-10)**<br> |<br>**对应中文标签**<br> |<br>**英文标签 (11\-19)**<br> |<br>**对应中文标签**<br> |
|---|---|---|---|
|[happy] |[开心] |[frustrated] |[懊恼] |
|[excited] |[兴奋] |[sarcastic] |[讽刺] |
|[sad] |[伤心] |[stammering] |[结巴] |
|[angry] |[生气] |[whispering] |[耳语] |
|[nervous] |[紧张] |[shouting] |[大喊] |
|[fearful] |[害怕] |[muttering] |[嘟囔] |
|[panicked] |[惊慌] |[tired] |[疲惫] |
|[surprised] |[惊讶] |[crying] |[哭着说] |
|[disgusted] |[厌恶] |[trembling] |[声音发抖] |
|[desperate] |[急切] | | |

* ### **副语言类型：17个**

|<br>**英文标签 (1\-9)**<br> |<br>**对应中文标签**<br> |<br>**英文标签 (10\-17)**<br> |<br>**对应中文标签**<br> |
|---|---|---|---|
|[laughs] |[笑声] |[pants] |[急喘] |
|[chuckles] |[轻笑] |[wheezing] |[喘鸣声] |
|[giggles] |[咯咯笑] |[clears throat] |[清嗓子] |
|[sobs] |[抽泣] |[coughs] |[咳嗽声] |
|[scoffs] |[嗤笑] |[groans] |[痛哼] |
|[inhales deeply] |[深吸气] |[sniffs] |[吸鼻子] |
|[gasps] |[倒吸气] |[sneezes] |[喷嚏声] |
|[exhales sharply] |[急呼气] |[yawns] |[打哈欠] |
|[sighs] |[叹气] | | |

# **三、接口使用说明**

## **3.1 不同接口适用场景**

|接口 |**场景** |**输入** |**输出** |
|---|---|---|---|
|单向流式 |一句话合成、有声书、客户攒包场景 |输入一整段完整文本 |TTS音频流式输出 |
|双向流式 |上游为LLM、Voice Agent对话场景 |输入流式文本片段 |TTS音频流式输出 |
|一次性合成接口 |离线场景 |输入一整段完整文本 |完整音频 |

## **3.2 标签解析的限制**

1. 括号

   解析形式**仅包括英文[]** ，严格作为inlinetag提取，业务需要保证括号内容就是inlinetag信息 **（不支持中文括号）**

2. ### 非法过滤

   解析结果被查表过滤，不支持的括号内文本会被过滤掉也不会读出来；

   1. 如：[sad]合法，[\*sad\*]非法会被过滤掉，也不会被读出来

   2. 合法的inlinetag包括模型支持的标签、以及我们支持的11labs竞品支持的映射标签、以及部分相近单词（预防LLM幻觉）的标签（封闭集合）

3. ### 长度要求

   inlinetag长度**不能超过100字符**，超长会被认为是正常文本，会被读出来

4. ### 括号inlinetag作用域

   1. **控制类标签：** 控制类标签用于设定语音的情感或风格。将标签写在文本中，**标签会作用于其后的所有文本，直到遇到下一个控制类标签，或因句子较长被自动切分为止。**

```Markdown
# 在线服务会因为文本超长切轮（round）

round 1: [sad] Consider this your Battle Brief. This morning was about a quarter of the patrol we’d regularly fly, so normally we’d just be getting back about now and reporting our findings to the commander. 

round 2: [sad]对round2几乎无作用

But for the sake of killing time, since we’re in this room as the reaction flight for this afternoon, let’s pretend we’d come across a newly fortified enemy outpost crossing our border… here.
```

   2. **副语言类标签：** 副语言类标签用于**在文本的当前位置插入一段拟声效果**，不影响前后文本的情感风格。

# **四、快速上手**

**直接在 text 文本中按需要插入标签即可，标签本身不会被朗读。**

**英文示例**

```Plain Text
[in pain] Come on, push through it! My quads feel like they are literally tearing apart right now, but I have to get this weight up. [groans] Don't drop it now, lock out the knees! Almost there, just one more inch to go! [panting] Holy cow, I actually did it. [happy] I cannot believe I finally hit that personal record!
```

参考音频 Prompt：[hero_en02_prompt.wav](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_b50db8a5bcb6da24afd5fa97b3085c81.wav)
   添加标签后的合成效果：[hero_en02_inlinetag_demo_1018_en_000018.wav](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_f1bc164167868aedcbd8661e38851517.wav)

### **中文示例**

```Plain Text
[happy] 这家路边摊的麻辣烫绝了呀，我就说晚上出来吃宵夜准没错吧。[coughs] 我的妈呀，红油直接呛到气管里去了，辣死我了。[hurried] 快点快点，把你手边那瓶冰矿泉水递给我！[sighs] 总算活过来了，这口冰水简直是救命稻草。
```

参考音频 Prompt ：[02_zh_prompt.wav](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_2de83ec405d4d413a031e7f3e0480633.wav)
   添加标签后的合成效果：[02_zh_inlinetag_demo_1018_zh_000074.wav](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_529c517c6c1ffd04280da43a23cb31b8.wav)

### **更多实践示例**

|prompt |text |SeedTTS\-3.0 |
|---|---|---|
| <br><br>[character_zh_02.wav](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_d64d9f3d1eff3e983b6c35a85e7e71a4.wav)<br> |`[sad]`到今天我也没能想明白，我们究竟是从哪一步开始，把原本好端端的两个人一点一点弄丢的，明明不久前还什么都好好的。`[sighs]`那些说好要一起去看的海、一起走过的老街、一起完成的一长串计划，如今再翻出来，只剩满满一页写好却再也用不上的安排。`[sniffs]`我一直以为眼泪早就流干了，可只要想到你转身离开时那个头也不回的背影，鼻腔里还是忍不住一阵阵发酸。`[crying]`我真的好想再当面问你一句，这么长的相处里，你有没有过哪怕一秒钟，是真的舍不得、真的想留下来的。`[sobbing]`可这句话我再也没有机会讲出口了，也不会再有人坐在我对面，认认真真给我一个答案了。 | <br><br>[inline31_zh_002_character_zh_02__open.wav](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_60ab77c4efd7955f8287b04833be13c6.wav)<br><br><br> |
|[IP_zh_04.wav](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_9da25dcb6cfc3bc3826aaa8104250ae0.wav)<br> |`[coughs]`这嗓子从昨天夜里就跟被砂纸磨过一样，喝多少温水都压不下去，胸口还闷得慌。`[groans]`浑身骨头缝里都在发酸，一动就疼，量了体温三十九度二，脑袋昏昏沉沉像塞了一团棉花。`[tired]`连从床头挪到客厅倒杯水，我都得中途歇上两回，整个人一点力气都使不上来。`[sniffs]`鼻子彻底堵死了，一句话都得张着嘴才说得囫囵，这滋味实在是太难熬了。`[exhales sharply]`算了，先把退烧药按量吃下去，好好睡上一觉，剩下的事等我烧退了再慢慢收拾吧。 | <br><br>[inline31_zh_014_IP_zh_04__open.wav](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_7acf68628f0e337214af67e69ccb660f.wav)<br><br><br> |
|[live_zh_04.wav](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_101e29c7907f37b62af3ad08eef11904.wav)<br> |`[tired]`今晚这酒喝得是真上头，我脑子晕乎乎的，可心里那点事反倒比平时看得更清楚了。`[sighs]`忙活了这么多年，回头一看，好像什么都攥在手里，又好像什么都没能真正留住。`[scoffs]`那些饭桌上称兄道弟的，真到你为难的时候，能有几个愿意搭把手，我心里早就有数了。`[groans]`别扶我，我没醉，就是这腿有点不听使唤，让我在这儿再多坐一会儿，吹吹风就好。`[exhales sharply]`算了，不说这些扫兴的了，难得今天能敞开聊，剩下的这杯，咱俩一口干了它。 | <br><br>[inline31_zh_018_live_zh_04__open.wav](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_2e42164825484cec28f0456476bb247d.wav)<br><br><br> |
| <br><br>[freetalk_zh_02.wav](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_8e561e5f6cce6f6f2bb78f2188692368.wav)<br><br><br> |`[sad]`成绩单我翻来覆去看了好几遍，那个分数明明白白摆在那儿，我离及格线就差了那么一点点。`[crying]`为了这场考试，我整整熬了两个月的夜，笔记记满了三大本，可到头来还是没能考过。`[sniffs]`我不是怕被人笑话，我是不知道该怎么跟一直供我念书的爸妈开口，他们那么信我。`[desperately]`老师，求您帮我看看还有没有补考或者重修的路子，只要能再给我一次机会，我什么苦都愿意吃。`[sobbing]`我真的不甘心就这样被刷下来，这半年吃过的那些苦，我实在没法说服自己就这么算了。 |[inline31_zh_009_freetalk_zh_02__open.wav](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_1415668a51469450caad69680382e025.wav)<br><br><br> |
|[live_zh_04 (1).wav](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_43016adab373023741c35cf017b434c6.wav)<br> |`[gasps]`我刚拉开衣柜门，里面猛地跳出个戴面具的人影，我当场就尖叫着弹开了老远。`[panicked]`那一瞬间我脑子彻底空白，心脏狂跳，手里的杯子啪一下摔在地上碎成了好几瓣。`[laughs]`结果面具一摘，是你这个臭小子，我说今天怎么一进门就鬼鬼祟祟的，原来在这儿埋伏。`[scoffs]`就你这演技也好意思吓人，那面具都歪得快挂不住了，还在这儿装神弄鬼半天。`[exhales sharply]`行了，先让我把这口气顺过来，心还在扑通扑通跳，这个仇我可给你记下了。 |[inline31_zh_048_live_zh_04__closed.wav](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_db67916448eaf13dac12474d85a3d280.wav)<br><br><br> |
| <br><br>[freetalk_en_01.wav](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_76244a6b26d33196a63df03d0ac85b67.wav)<br><br><br> |`[sobbing]`At the memorial, holding his portrait, I couldn't get out a single complete sentence.` [crying]`He left so suddenly, just yesterday he promised to take me fishing this weekend. `[sniffs]`The white flowers in the hall sting my eyes, memories keep flooding up one after another.`[sad]`From now on, no one in this world will call me by the little name only he ever used.<br><br> |[tob_emo_inline_en98_0922_en_068_freetalk_en_01__open.wav](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_acf684dc68381eaba8d86e871235bd45.wav)<br> |
| <br><br>[podcast_en_02 (1).wav](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_aa8fa743f1519ced206d76b124e6ac66.wav)<br><br><br> <br><br> |`[clears throat]`Quiet in the meeting room please, let me clear my throat and read out this quarter's financials.`[surprised]`Net profit is up forty percent year over year, a number even the board didn't see coming.`[happy]`Everyone's hard work this half year paid off, the year\-end bonus will not disappoint you.` [chuckles]`Don't celebrate too soon though, next year's target I'm bumping up a notch. |[tob_emo_inline_en98_0922_en_051_podcast_en_02__open.wav](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_094eaff52fd5d0e08423338d19634290.wav)<br><br><br> |
| <br><br>[IP_en_03.wav](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_cbe2bc33d5078d2657158150cef0e644.wav)<br><br><br> |`[coughs]`A whole shift breathing the dust down the shaft, and the cough gets worse the moment I lie down at night. `[groans]`Bent over working underground for eight hours, my spine feels like it'll snap in two.`[tired]`The rotating shifts wrecked my body clock, day or night I can't sleep soundly. `[sighs]`A couple more years to save enough, then whatever it takes I'm finding easier work up top.<br><br> |[tob_emo_inline_en98_0922_en_073_IP_en_03__closed.wav](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_14b187e2c34f912474fe2d04dceffb0e.wav)<br> |
|[freetalk_en_01.wav](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_e30245b1be929187d9f1f38322b5b04c.wav)<br> |`[tired]`It's two in the morning, this proposal is on its seventh revision, my eyes are so dry the words are doubling up.` [sighs]`I really thought I'd wrap up tonight, but the client just tossed out the whole direction, so today was for nothing. [groans]My neck and shoulders are locked up like concrete, one turn and everything aches, I cannot sit in this chair another minute.`[frustrated]`What kills me most is the requirements change three times a day, I don't even know which version they actually want.` [exhales sharply]`Fine, let me catch my breath, brew a strong cup, whatever's left I'm forcing myself to finish tonight.<br><br> |[tob_emo_inline_en98_0922_en_008_freetalk_en_01__closed.wav](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_b1cdb2ecf0bbfe97350bb9a5683f4ea5.wav)<br> |
| <br><br>[service_en_03.wav](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_62129f46506b828ef2d2071857302e8f.wav)<br><br><br> |`[nervously]`I'm about to go on stage, hundreds of people out there, my heart's pounding so hard the script is trembling in my hand. `[stammers]`G\-good evening everyone, the topic I'm, I'm sharing tonight is about the power of persistence.` [clears throat]`Allow me to adjust the mic height, and to catch my breath for a second. `[inhales deeply]`Okay, I'll take one deep breath, and now let's officially begin tonight's talk.<br><br> |[tob_emo_inline_en98_0922_en_023_service_en_03__closed.wav](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_b7f2db616ca04ac652b9c97394866c12.wav)<br> |
| <br><br>[character_en_04.wav](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_8b4710e68c7b4c1d0629195ddeb13496.wav)<br><br><br> |`[fearful]`I heard rustling in the living room in the middle of the night, I didn't dare take a single breath.` [gasps]`That dark shape is creeping along the wall, why is it drifting closer and closer to the bedroom door.`[panicked]`My phone is charging in the living room, right now I don't even have the guts to reach for it. `[shouting]`Who, who's there, I've already called the police, you'd better get out right now!<br><br> |[tob_emo_inline_en98_0922_en_034_character_en_04__open.wav](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_224d6d967758bfc147624b551ec24ad7.wav)<br> |
| <br><br>[character_en_01.wav](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_fef5e9751a903f141ad9bbbe8dc6d831.wav)<br><br><br> |`[pants]`The last stretch to the summit was practically on all fours, my heart pounding so hard I could hear it. `[inhales deeply]`Reaching the top I bend over and gulp down the mountain air in deep breaths. `[groans]`My thighs are trembling like sifting flour, I have to brace on a rock just to stand back up.` [exhales sharply]`But looking at this sea of clouds below, every gasp and ache is completely worth it. |[tob_emo_inline_en98_0922_en_061_character_en_01__open.wav](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_8de6a14c36c108ccc5a3fb68481254a3.wav)<br> |

# **五、使用最佳实践**

## **5.1  用标签明确表达情绪，情绪转折处要切换标签**

* 不加标签：

```Plain Text
项目已经交付了。今晚一起吃饭吧。
```

* 加入情绪：

```Plain Text
[happy] 项目已经交付了。今晚一起吃饭吧。
```

* 转折处未切换（情绪表达不充分）：

```Plain Text
[sad] 原以为这次没机会了。刚收到通知，我们入选了！
```

* 在转折处明确切换（推荐）：

```Plain Text
[sad] 原以为这次没机会了。[happy] 刚收到通知，我们入选了！
```

## **5.2 副语言标签不要与拟声词重复书写**

* 不推荐：`[laughs] `哈哈哈，这个主意太好了！（标签已生成笑声，再写"哈哈哈"会重复）

* 推荐：`[laughs] `这个主意太好了！

* 情绪与拟声可组合使用：`[happy] `这个主意太好了！`[laughs] `我们今晚就试试。

## **5.3 只使用标签集合内的写法，不要自造标签**

* 不支持的写法：`[开心到飞起] `我们终于入选了！

* 推荐集合中的写法：`[excited] `我们终于入选了！

# **六、如何为文本添加标签**

## **6.1 控制台一键添加**

## 在控制台合成页面使用官方提供的标签生成能力，自动为文本打上标签。

![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_4d0f6269ec51be7698d293044fca624c.png)![图片](https://portal.volccdn.com/obj/volcfe/cloud-universal-doc/upload_94f9c59bdbb4edf81623fbe7b578288c.png)

## **6.2 SeedTTS 3.0 合成文本Skill**

平台提供合成文本优化技能，方便您对合成文本进行调优。

   **在本地项目中通过 Agent 安装**：

   ```Markdown
   请按照 https://doubao-speech.tos-cn-beijing.volces.com/skills.md 安装 seedtts30-pe。
   ```

 **      使用方式**：在 Agent 对话框输入以下指令，开始调试合成文本。

```Plain Text
请使用 seedtts30-pe Skill 优化以下合成文本，只优化文字，不生成音频：
<你的合成文本内容>
```
