← [上一页: 8.1.注册用户](CloudAPI-8.1.注册用户) | [下一页: 8.1.2.范例](CloudAPI-8.1.2.范例)

---

# 8.1.1.JSON请求数据格式

| 类型                  | 定义                | 必须 | 描述                           |
|:--------------------|:------------------|:---|:-----------------------------|
| Interface Name      | RegisterUser      |    | 用户注册                         |
| Partial URL         | auth.RegisterUser |    |                              |
| Content Type        | application/json  |    |                              |
| HTTP Method         | POST              |    |                              |
| **Request Content** | **system**        |    |                              |
|                     | &emsp;`ver`       | Y  | 1.0                          |
|                     | &emsp;`lang`      | Y  | en                           |
|                     | &emsp;`sign`      | Y  | 签名值                          |
|                     | &emsp;`userid`    | Y  | UserID,固定"10001"             |
|                     | &emsp;`appkey`    | Y  | appkey                       |
|                     | &emsp;`time`      | Y  | UTC时间戳，自1970年1月1日起计算的时间,单位为秒 |
|                     | **method**        | Y  | RegisterUser                 |
|                     | **params**        |    |                              |
|                     | &emsp;`email`     | Y  | 注册用户Email，与手机号二选一            |
|                     | &emsp;`mobile`    | O  | 手机号，与email二选一                |
|                     | &emsp;`pwd`       | Y  | 密码                           |
|                     | &emsp;`nick`      | O  | 昵称                           |
|                     | &emsp;`rgn`       | Y  | 用户所在区域                       |
|                     | **id**            | Y  | 消息id号                        |

Note:

rgn为开发者根据实际需求需要填写的参数，表示注册用户所处区域，即所在国家或区域。原则上不可不填写，若不填即默认为中国大陆区(
cn），其它区域参照附录1，rgn填写为国际域名缩写。

RegisterUser方法不涉及对已有用户的操作，故其userid和usertoken使用默认值userid="10001",usertoken="10001". -

RegisterUser的接口请求地址，开发者需要根据传入的rgn找到对应的svrrgnid来使用该方法，参照 附录1 和附录2。


---

← [上一页: 8.1.注册用户](CloudAPI-8.1.注册用户) | [下一页: 8.1.2.范例](CloudAPI-8.1.2.范例)

[📋 返回目录](Home)