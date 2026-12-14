# W14 预习：先给助手加“看”

选择“看图写话”：现有 Capstone 是中文学习助手，教学图片可以生成题目，复用作文反馈链路。语音先保留素材，后续再接 ASR；转写文字本身不足以判断发音或流利度，不能把转写后的文字点评当作音频评分。

## 骨架走读
multimodal.py 为教师提供的原文件，未冒充新写实现。
- vl_client：读取 DASHSCOPE_API_KEY，按需建立视觉客户端。
- image_to_exercise：读取图片为 base64，经视觉接口生成一道题和三条评分要点。骨架把 MIME 固定为 image/jpeg，因此本次准备 JPEG。
- asr_client / speech_to_text：读取 OPENAI_API_KEY，上传音频获取转写。
- main：查找素材，执行看图或语音，再调用 llm 做文本点评。它依赖仓库根 weekpath 和 llm 路径；本包只做预习，不宣称整个 W14 链路已运行。

## 自编素材
- data/pic1.jpg：虚构周末学习计划表，程序绘制，没有真人、学生信息或外部图片。
- data/student_speech.wav：macOS 本机 Tingting 合成语音，不是学生录音，也不是已接通的云端 ASR。22050Hz、16bit PCM。
- data/audio_script.txt：音频对应的自编原文。

教学目标：用“先……再……最后……”说明时间顺序。看图问题：星期六先做什么？午饭在哪里？最后去哪里？用至少三句话介绍计划。

## 待完成的真实接口验收
本次检查的 WorkBuddy 仓库与 Downloads 仓库均没有 .env 文件，未使用个人密钥发请求，不能声称“密钥已调通”。请在自己的本地环境配置所选视觉/语音服务密钥后运行一次最小请求，记录模型、日期、成功/失败及脱敏响应，不提交密钥。不要把文本模型密钥等同于视觉/ASR 可用凭据。

骨架默认在根 data/ 查找 student_speech.mp3。本次素材为 WAV：正式接入时可直接调用 speech_to_text 指向该 WAV，或将骨架查找名改成 student_speech.wav；不要仅改扩展名伪装成 MP3。本次未改动仓库旧 weekpath 或 llm。
