← [上一页: 3.13.GetACCodes 获取空调遥控器红外码](3.13.GetACCodes-获取空调遥控器红外码) | [下一页: 3.13.2.范例](SPOT-3.13.2.范例)

---

### 3.13.1.JSON请求数据格式

| 类型                  | 定义               | 必须 | 描述                                                           |
|:--------------------|:-----------------|:---|:-------------------------------------------------------------|
| Interface Name      | GetACCodes       |    | 获取空调遥控器红外码                                                   |
| Partial URL         | irapi.GetACCodes | Y  |                                                              |
| Content Type        | application/json | Y  |                                                              |
| HTTP Method         | HTTP POST        | Y  |                                                              |
| **Request Content** | **system**       |    |                                                              |
|                     | &emsp;`ver`      | Y  | 1.0                                                          |
|                     | &emsp;`lang`     | Y  | en                                                           |
|                     | &emsp;`sign`     | Y  | 签名值                                                          |
|                     | &emsp;`userid`   | Y  | 该接口不涉及用户操作，这里的userid为固定值"10001"，签名时用到的usertoken也为固定值"10001"  |
|                     | &emsp;`appkey`   | Y  | appkey                                                       |
|                     | &emsp;`did`      | O  | (可选)终端唯一id                                                   |
|                     | &emsp;`time`     | Y  | UTC时间戳，自1970年1月1日起计算的时间，单位为秒                                 |
|                     | **method**       | Y  | GetACCodes                                                   |
|                     | **params**       |    |                                                              |
|                     | &emsp;`category` | Y  | 遥控器的category，请查看GetCategory的返回消息                             |
|                     | &emsp;`brand`    | Y  | 遥控器的brand，请查看GetBrands的返回消息                                  |
|                     | &emsp;`idx`      | Y  | 遥控器的idx，请查看GetRemoteIdxs的返回消息                                |
|                     | &emsp;`key`      | Y  | 当前键值操作方式：power:电源开关 mode:模式切换 temp:温度变化 wind:风速变化 swing:风向变化 |
|                     | &emsp;`power`    | Y  | 开关(2) 1=开；0=关                                                |
|                     | &emsp;`mode`     | Y  | 运转模式(5) 0=自动 1=制冷 2=除湿 3=送风 4=制热                             |
|                     | &emsp;`temp`     | Y  | 温度(15) 16-30度                                                |
|                     | &emsp;`wind`     | Y  | 风速(4) 0=自动 1=风速1 2=风速2 3=风速3                                 |
|                     | &emsp;`swing`    | Y  | 风向(5) 0=自动 1=风向1 2=风向2 3=风向3 4=风向4                           |
|                     | **id**           | Y  | 消息id号                                                        |


---

← [上一页: 3.13.GetACCodes 获取空调遥控器红外码](3.13.GetACCodes-获取空调遥控器红外码) | [下一页: 3.13.2.范例](SPOT-3.13.2.范例)

[📋 返回目录](Home)