← [上一页: 3.10.GetCustomKeys 获取自定义遥控器按键列表](3.10.GetCustomKeys-获取自定义遥控器按键列表) | [下一页: 3.10.2.范例](SPOT-3.10.2.范例)

---

### 接口定义: GetCustomKeys

| 类型                  | 定义                  | 必须 | 描述                                      |
|:--------------------|:--------------------|:---|:----------------------------------------|
| Interface Name      | GetCustomKeys       |    | 获取自定义遥控器按键列表                            |
| Partial URL         | irapi.GetCustomKeys | Y  |                                         |
| Content Type        | application/json    | Y  |                                         |
| HTTP Method         | HTTP POST           | Y  |                                         |
| **Request Content** | **system**          |    |                                         |
|                     | &emsp;`ver`         | Y  | 1.0                                     |
|                     | &emsp;`lang`        | Y  | en                                      |
|                     | &emsp;`sign`        | Y  | 签名值                                     |
|                     | &emsp;`userid`      | Y  | User ID                                 |
|                     | &emsp;`appkey`      | Y  | appkey                                  |
|                     | &emsp;`did`         | O  | (可选)终端唯一id                              |
|                     | &emsp;`time`        | Y  | UTC时间戳，自1970年1月1日起计算的时间，单位为秒            |
|                     | **method**          | Y  | GetCustomKeys                           |
|                     | **params**          |    |                                         |
|                     | &emsp;`agt`         | Y  | 超级碗的agt，请查看EpGetAllAgts的返回消息            |
|                     | &emsp;`ai`          | Y  | 超级碗上已创建的自定义遥控器的id，请查看GetRemoteList的返回消息 |
|                     | &emsp;`category`    | Y  | 遥控器的category，请查看GetRemoteList的返回消息      |
|                     | &emsp;`brand`       | Y  | 遥控器的brand，请查看GetRemoteList的返回消息         |
|                     | **id**              | Y  | 消息id号                                   |


---

← [上一页: 3.10.GetCustomKeys 获取自定义遥控器按键列表](3.10.GetCustomKeys-获取自定义遥控器按键列表) | [下一页: 3.10.2.范例](SPOT-3.10.2.范例)

[📋 返回目录](Home)