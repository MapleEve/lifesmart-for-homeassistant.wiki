[下一页: 2.LifeSmart超级碗(SPOT)OpenAPI交互流程图](2.LifeSmart超级碗(SPOT)OpenAPI交互流程图)

---

## 1.前言

LifeSmart超级碗(SPOT)，是LifeSmart公司推出的一款高颜值家居产品，它通过学习生活中红外遥控器将繁杂的遥控超级碗揽括其中，让用户体验便捷的生活。

本文介绍了LifeSmart超级碗(SPOT)
对外接口，使得第三方应用可以方便快捷的对LifeSmart超级碗进行操作，用户可以往Sendkeys接口输入category，brand，idx，keys四个变量将红外码发送给超级碗，实现对家电的控制。这里的category，brand，idx可分别通过GetCategory，GetBrands，GetRemoteldxs获取，idx，keys分别表示遥控器的索引和遥控器按键。而用户还可以使用LifeSmart超级碗对外接口，添加多个遥控器到超级碗，以及对遥控器的管理等操作。更多API的介绍请参考正文。

本文档所列举API仅针对超级碗SPOT(万能遥控器)操作，HTTPS请求数据格式规范以及数据签名方式请参考《LifeSmart云平台服务接口》

其中GetCategory、GetBrands、GetRemoteldxs、GetCodes、GetACCodes方法不涉及对用户的操作，故其签名中的userid和usertoken使用默认值userid="
10001"，usertoken="10001"


---

[下一页: 2.LifeSmart超级碗(SPOT)OpenAPI交互流程图](2.LifeSmart超级碗(SPOT)OpenAPI交互流程图)

[📋 返回目录](Home)