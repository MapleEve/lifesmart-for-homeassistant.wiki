← [上一页: 3.4.GetRemoteList 获取超级碗上的遥控器列表](3.4.GetRemoteList-获取超级碗上的遥控器列表) | [下一页: 3.4.2.范例](SPOT-3.4.2.范例)

---

### 接口定义: GetRemoteList

| 类型                  | 定义                  | 必须 | 描述                               |
|:--------------------|:--------------------|:---|:---------------------------------|
| Interface Name      | GetRemoteList       |    | 获取超级碗上的遥控器列表                     |
| Partial URL         | irapi.GetRemoteList | Y  |                                  |
| Content Type        | application/json    | Y  |                                  |
| HTTP Method         | HTTP POST           | Y  |                                  |
| **Request Content** | **system**          |    |                                  |
|                     | &emsp;`ver`         | Y  | 1.0                              |
|                     | &emsp;`lang`        | Y  | en                               |
|                     | &emsp;`sign`        | Y  | 签名值                              |
|                     | &emsp;`userid`      | Y  | User ID                          |
|                     | &emsp;`appkey`      | Y  | appkey                           |
|                     | &emsp;`did`         | O  | (可选)终端唯一id                       |
|                     | &emsp;`time`        | Y  | UTC时间戳，自1970年1月1日起计算的时间，单位为秒     |
|                     | **method**          | Y  | GetRemoteList                    |
|                     | **params**          |    |                                  |
|                     | &emsp;`agt`         | Y  | 欲查询的超级碗的agt，请查看EpGetAllAgts的返回消息 |
|                     | **id**              | Y  | 消息id号                            |


---

← [上一页: 3.4.GetRemoteList 获取超级碗上的遥控器列表](3.4.GetRemoteList-获取超级碗上的遥控器列表) | [下一页: 3.4.2.范例](SPOT-3.4.2.范例)

[📋 返回目录](Home)