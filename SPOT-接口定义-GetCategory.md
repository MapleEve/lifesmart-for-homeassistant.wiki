← [上一页: 3.1.GetCategory 获取支持的遥控器种类](3.1.GetCategory-获取支持的遥控器种类) | [下一页: 3.1.2.范例](SPOT-3.1.2.范例)

---

### 接口定义: GetCategory

| 类型                  | 定义                | 必须 | 描述                                                            |
|:--------------------|:------------------|:---|:--------------------------------------------------------------|
| Interface Name      | GetCategory       |    | 获取支持的遥控器种类                                                    |
| Partial URL         | irapi.GetCategory | Y  |                                                               |
| Content Type        | application/json  | Y  |                                                               |
| HTTP Method         | HTTP POST         | Y  |                                                               |
| **Request Content** | **system**        |    |                                                               |
|                     | &emsp;`ver`       | Y  | 1.0                                                           |
|                     | &emsp;`lang`      | Y  | en                                                            |
|                     | &emsp;`sign`      | Y  | 签名值                                                           |
|                     | &emsp;`userid`    | Y  | 该接口不涉及用户操作, 这里的userid为固定值"10001", 签名时用到的usertoken也为固定值"10001" |
|                     | &emsp;`appkey`    | Y  | appkey                                                        |
|                     | &emsp;`did`       | O  | (可选)终端唯一id                                                    |
|                     | &emsp;`time`      | Y  | UTC时间戳, 自1970年1月1日起计算的时间, 单位为秒                                |
|                     | **method**        | Y  | GetCategory                                                   |
|                     | **id**            | Y  | 消息id号                                                         |


---

← [上一页: 3.1.GetCategory 获取支持的遥控器种类](3.1.GetCategory-获取支持的遥控器种类) | [下一页: 3.1.2.范例](SPOT-3.1.2.范例)

[📋 返回目录](Home)