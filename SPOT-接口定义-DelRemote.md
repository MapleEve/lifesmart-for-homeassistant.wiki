← [上一页: 3.6. DelRemote 从超级碗删除遥控器](3.6.-DelRemote-从超级碗删除遥控器) | [下一页: 3.6.2.范例](SPOT-3.6.2.范例)

---

### 接口定义: DelRemote

| 类型                  | 定义               | 必须 | 描述                               |
|:--------------------|:-----------------|:---|:---------------------------------|
| Interface Name      | DelRemote        |    | 从超级碗删除遥控器                        |
| Partial URL         | irapi.DelRemote  | Y  |                                  |
| Content Type        | application/json | Y  |                                  |
| HTTP Method         | HTTP POST        | Y  |                                  |
| **Request Content** | **system**       |    |                                  |
|                     | &emsp;`ver`      | Y  | 1.0                              |
|                     | &emsp;`lang`     | Y  | en                               |
|                     | &emsp;`sign`     | Y  | 签名值                              |
|                     | &emsp;`userid`   | Y  | User ID                          |
|                     | &emsp;`appkey`   | Y  | appkey                           |
|                     | &emsp;`did`      | O  | (可选)终端唯一id                       |
|                     | &emsp;`time`     | Y  | UTC时间戳，自1970年1月1日起计算的时间，单位为秒     |
|                     | **method**       | Y  | DelRemote                        |
|                     | **params**       |    |                                  |
|                     | &emsp;`agt`      | Y  | 欲操作的超级碗的agt，请查看EpGetAllAgts的返回消息 |
|                     | &emsp;`id`       | Y  | 欲删除的遥控器的id，请查看GetRemoteList的返回消息 |
|                     | **id**           | Y  | 消息id号                            |


---

← [上一页: 3.6. DelRemote 从超级碗删除遥控器](3.6.-DelRemote-从超级碗删除遥控器) | [下一页: 3.6.2.范例](SPOT-3.6.2.范例)

[📋 返回目录](Home)