← [上一页: 3.16.GetACRemoteState 获取空调遥控器当前设置](3.16.GetACRemoteState-获取空调遥控器当前设置) | [下一页: 3.16.2.范例](SPOT-3.16.2.范例)

---

### 3.16.1.JSON请求数据格式

| Type                | Definition             | Must | Description                      |
|---------------------|------------------------|------|----------------------------------|
| Interface Name      | GetACRemoteState       |      | 获取空调遥控器当前设置                      |
| Partial URL         | irapi.GetACRemoteState | Y    |                                  |
| Content Type        | application/json       | Y    |                                  |
| HTTP Method         | HTTP POST              | Y    |                                  |
| **Request Content** | **system**             |      |                                  |
|                     | &emsp;`ver`            | Y    | 1.0                              |
|                     | &emsp;`lang`           | Y    | en                               |
|                     | &emsp;`sign`           | Y    | 签名值                              |
|                     | &emsp;`userid`         | Y    | User ID                          |
|                     | &emsp;`appkey`         | Y    | appkey                           |
|                     | &emsp;`did`            | O    | (可选)终端唯一id                       |
|                     | &emsp;`time`           | Y    | UTC时间戳，自1970年1月1日起计算的时间，单位为秒     |
|                     | **method**             | Y    | GetACRemoteState                 |
|                     | **params**             |      |                                  |
|                     | &emsp;`agt`            | Y    | 欲操作的超级碗的agt，请查看EpGetAllAgts的返回消息 |
|                     | &emsp;`ai`             | Y    | 欲查询的遥控器的id，请查看GetRemoteList的返回消息 |
|                     | **id**                 | Y    | 消息id号                            |


---

← [上一页: 3.16.GetACRemoteState 获取空调遥控器当前设置](3.16.GetACRemoteState-获取空调遥控器当前设置) | [下一页: 3.16.2.范例](SPOT-3.16.2.范例)

[📋 返回目录](Home)