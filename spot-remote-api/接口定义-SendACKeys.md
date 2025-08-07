← [上一页: 3.9.SendACKeys发送空调遥控器指令](3.9.SendACKeys发送空调遥控器指令) | [下一页: 3.9.2.范例](SPOT-3.9.2.范例)

---

### 接口定义: SendACKeys

| 类型                  | 定义                | 必须 | 描述                                                                                                                                           |
|:--------------------|:------------------|:---|:---------------------------------------------------------------------------------------------------------------------------------------------|
| Interface Name      | SendACKeys        |    | 发送空调遥控器指令                                                                                                                                    |
| Partial URL         | irapi.SendACKeys  | Y  |                                                                                                                                              |
| Content Type        | application/json  | Y  |                                                                                                                                              |
| HTTP Method         | HTTP POST         | Y  |                                                                                                                                              |
| **Request Content** | **system**        |    |                                                                                                                                              |
|                     | &emsp;`ver`       | Y  | 1.0                                                                                                                                          |
|                     | &emsp;`lang`      | Y  | en                                                                                                                                           |
|                     | &emsp;`sign`      | Y  | 签名值                                                                                                                                          |
|                     | &emsp;`userid`    | Y  | User ID                                                                                                                                      |
|                     | &emsp;`appkey`    | Y  | appkey                                                                                                                                       |
|                     | &emsp;`did`       | O  | (可选)终端唯一id                                                                                                                                   |
|                     | &emsp;`time`      | Y  | UTC时间戳，自1970年1月1日起计算的时间，单位为秒                                                                                                                 |
|                     | **method**        | Y  | SendACKeys                                                                                                                                   |
|                     | **params**        |    |                                                                                                                                              |
|                     | &emsp;`agt`       | Y  | 超级碗的agt，请查看EpGetAllAgts的返回消息                                                                                                                 |
|                     | &emsp;`me`        | Y  | 欲操作的超级碗的me，请查看EpGetAll的返回消息                                                                                                                  |
|                     | &emsp;`category`  | Y  | 欲操作的遥控器的category，请查看GetCategory的返回消息                                                                                                         |
|                     | &emsp;`brand`     | Y  | 欲操作的遥控器的brand，请查看GetBrands的返回消息                                                                                                              |
|                     | &emsp;`idx`       | O  | 欲操作的遥控器的idx，请查看GetRemoteIdxs的返回消息                                                                                                            |
|                     | &emsp;`ai`        | O  | 欲操作的遥控器的id（超级碗已经建好的），请查看GetRemoteList的返回消息                                                                                                   |
|                     | &emsp;`key`       | Y  | 当前键值操作方式：power:电源开关, mode:模式切换, temp:温度变化, wind:风速变化, swing:风向变化                                                                             |
|                     | &emsp;`keyDetail` | O  | 空调下发一般是全码下发，红外码会包含开关、模式、温度、风速等。但存在一些空调码库，其开关与温度、模式等设置是分离的，这个时候在power为1，key为"power"的情况下，设置keyDetail为"POWER_ONLY"可以只开启空调而不设置温度、风速等。注意：这个属性区分码库 |
|                     | &emsp;`power`     | Y  | 开关(2) 1=开；0=关                                                                                                                                |
|                     | &emsp;`mode`      | Y  | 运转模式(5) 0=自动 1=制冷 2=除湿 3=送风 4=制热                                                                                                             |
|                     | &emsp;`temp`      | Y  | 温度(15)16-30度                                                                                                                                 |
|                     | &emsp;`wind`      | Y  | 风速(4) 0=自动 1=风速1 2=风速2 3=风速3                                                                                                                 |
|                     | &emsp;`swing`     | Y  | 风向(5) 0=自动 1=风向1 2=风向2 3=风向3 4=风向4                                                                                                           |
|                     | **id**            | Y  | 消息id号                                                                                                                                        |


---

← [上一页: 3.9.SendACKeys发送空调遥控器指令](3.9.SendACKeys发送空调遥控器指令) | [下一页: 3.9.2.范例](SPOT-3.9.2.范例)

[📋 返回目录](Home)