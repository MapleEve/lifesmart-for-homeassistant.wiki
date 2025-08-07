← [上一页: 3.3.GetRemoteIdxs 获取相应的遥控器索引列表](3.3.GetRemoteIdxs-获取相应的遥控器索引列表) | [下一页: 3.3.2.范例](SPOT-3.3.2.范例)

---

### 接口定义: GetRemoteIdxs

| 类型                  | 定义                  | 必须 | 描述                                                          |
|:--------------------|:--------------------|:---|:------------------------------------------------------------|
| Interface Name      | GetRemoteIdxs       |    | 获取相应的遥控器的索引列表                                               |
| Partial URL         | irapi.GetRemoteIdxs | Y  |                                                             |
| Content Type        | application/json    | Y  |                                                             |
| HTTP Method         | HTTP POST           | Y  |                                                             |
| **Request Content** | **system**          |    |                                                             |
|                     | &emsp;`ver`         | Y  | 1.0                                                         |
|                     | &emsp;`lang`        | Y  | en                                                          |
|                     | &emsp;`sign`        | Y  | 签名值                                                         |
|                     | &emsp;`userid`      | Y  | 该接口不涉及用户操作，这里的userid为固定值"10001"，签名时用到的usertoken也为固定值"10001" |
|                     | &emsp;`appkey`      | Y  | appkey                                                      |
|                     | &emsp;`did`         | O  | (可选)终端唯一id                                                  |
|                     | &emsp;`time`        | Y  | UTC时间戳，自1970年1月1日起计算的时间，单位为秒                                |
|                     | **method**          | Y  | GetRemoteIdxs                                               |
|                     | **params**          |    |                                                             |
|                     | &emsp;`category`    | Y  | 遥控器的category，请查看GetCategory的返回消息                            |
|                     | &emsp;`brand`       | Y  | 遥控器的brand，请查看GetBrands的返回消息                                 |
|                     | **id**              | Y  | 消息id号                                                       |


---

← [上一页: 3.3.GetRemoteIdxs 获取相应的遥控器索引列表](3.3.GetRemoteIdxs-获取相应的遥控器索引列表) | [下一页: 3.3.2.范例](SPOT-3.3.2.范例)

[📋 返回目录](Home)