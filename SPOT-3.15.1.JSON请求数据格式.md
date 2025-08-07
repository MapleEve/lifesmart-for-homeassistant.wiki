← [上一页: 3.15.GetRemote 获取超级碗上的遥控器信息](3.15.GetRemote-获取超级碗上的遥控器信息) | [下一页: 3.15.2.范例](SPOT-3.15.2.范例)

---

### 3.15.1.JSON请求数据格式

| Type                | Definition       | Must | Description                                                                              |
|---------------------|------------------|------|------------------------------------------------------------------------------------------|
| Interface Name      | GetRemote        |      | 获取超级碗上的遥控器信息                                                                             |
| Partial URL         | irapi.GetRemote  | Y    |                                                                                          |
| Content Type        | application/json | Y    |                                                                                          |
| HTTP Method         | HTTP POST        | Y    |                                                                                          |
| **Request Content** | **system**       |      |                                                                                          |
|                     | &emsp;`ver`      | Y    | 1.0                                                                                      |
|                     | &emsp;`lang`     | Y    | en                                                                                       |
|                     | &emsp;`sign`     | Y    | 签名值                                                                                      |
|                     | &emsp;`userid`   | Y    | User ID                                                                                  |
|                     | &emsp;`appkey`   | Y    | appkey                                                                                   |
|                     | &emsp;`did`      | O    | (可选)终端唯一id                                                                               |
|                     | &emsp;`time`     | Y    | UTC时间戳，自1970年1月1日起计算的时间，单位为秒                                                             |
|                     | **method**       | Y    | GetRemote                                                                                |
|                     | **params**       |      |                                                                                          |
|                     | &emsp;`agt`      | Y    | 欲操作的超级碗的agt，请查看EpGetAllAgts的返回消息                                                         |
|                     | &emsp;`ai`       | Y    | 欲查询的遥控器的id，请查看GetRemoteList的返回消息                                                         |
|                     | &emsp;`needKeys` | Y    | 是否需要返回遥控器键值，参数有如下值：0：不需要返回遥控器键值；1：返回遥控器键名称数组；2：既返回遥控器键名称数组，也返回遥控器键对应的红外码以及名称（自定义遥控器存在名称） |
|                     | **id**           | Y    | 消息id号                                                                                    |


---

← [上一页: 3.15.GetRemote 获取超级碗上的遥控器信息](3.15.GetRemote-获取超级碗上的遥控器信息) | [下一页: 3.15.2.范例](SPOT-3.15.2.范例)

[📋 返回目录](Home)