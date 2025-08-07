← [上一页: 3.5.AddRemote 添加遥控器到超级碗](3.5.AddRemote-添加遥控器到超级碗) | [下一页: 3.5.2.范例](SPOT-3.5.2.范例)

---

### 接口定义: AddRemote

| 类型                  | 定义               | 必须 | 描述                                   |
|:--------------------|:-----------------|:---|:-------------------------------------|
| Interface Name      | AddRemote        |    | 添加遥控器到超级碗                            |
| Partial URL         | irapi.AddRemote  | Y  |                                      |
| Content Type        | application/json | Y  |                                      |
| HTTP Method         | HTTP POST        | Y  |                                      |
| **Request Content** | **system**       |    |                                      |
|                     | &emsp;`ver`      | Y  | 1.0                                  |
|                     | &emsp;`lang`     | Y  | en                                   |
|                     | &emsp;`sign`     | Y  | 签名值                                  |
|                     | &emsp;`userid`   | Y  | User ID                              |
|                     | &emsp;`appkey`   | Y  | appkey                               |
|                     | &emsp;`did`      | O  | (可选)终端唯一id                           |
|                     | &emsp;`time`     | Y  | UTC时间戳，自1970年1月1日起计算的时间，单位为秒         |
|                     | **method**       | Y  | AddRemote                            |
|                     | **params**       |    |                                      |
|                     | &emsp;`agt`      | Y  | 欲操作的超级碗的agt，请查看EpGetAllAgts的返回消息     |
|                     | &emsp;`me`       | Y  | 欲操作的超级碗的me，请查看EpGetAll的返回消息          |
|                     | &emsp;`category` | Y  | 欲添加的遥控器的category，请查看GetCategory的返回消息 |
|                     | &emsp;`brand`    | Y  | 欲添加的遥控器的brand，请查看GetBrands的返回消息      |
|                     | &emsp;`idx`      | Y  | 欲添加的遥控器的idx，请查看GetRemoteIdxs的返回消息    |
|                     | &emsp;`name`     | Y  | 欲添加的遥控器名称                            |
|                     | &emsp;`ext_loc`  | O  | 欲设置的遥控器扩展配置                          |
|                     | **id**           | Y  | 消息id号                                |


---

← [上一页: 3.5.AddRemote 添加遥控器到超级碗](3.5.AddRemote-添加遥控器到超级碗) | [下一页: 3.5.2.范例](SPOT-3.5.2.范例)

[📋 返回目录](Home)