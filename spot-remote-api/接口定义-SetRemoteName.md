← [上一页: 3.7.SetRemoteName 修改超级碗上遥控器的名称](3.7.SetRemoteName-修改超级碗上遥控器的名称) | [下一页: 3.7.2.范例](SPOT-3.7.2.范例)

---

### 接口定义: SetRemoteName

| 类型                  | 定义                  | 必须 | 描述                               |
|:--------------------|:--------------------|:---|:---------------------------------|
| Interface Name      | SetRemoteName       |    | 修改超级碗上遥控器的名称                     |
| Partial URL         | irapi.SetRemoteName | Y  |                                  |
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
|                     | **method**          | Y  | SetRemoteName                    |
|                     | **params**          |    |                                  |
|                     | &emsp;`agt`         | Y  | 欲操作的超级碗的agt，请查看EpGetAllAgts的返回消息 |
|                     | &emsp;`id`          | Y  | 欲设置的遥控器的id，请查看GetRemoteList的返回消息 |
|                     | &emsp;`name`        | Y  | 需设置的遥控器的名称                       |
|                     | **id**              | Y  | 消息id号                            |


---

← [上一页: 3.7.SetRemoteName 修改超级碗上遥控器的名称](3.7.SetRemoteName-修改超级碗上遥控器的名称) | [下一页: 3.7.2.范例](SPOT-3.7.2.范例)

[📋 返回目录](Home)