← [上一页: 3.2.GetBrands 获取相应种类的遥控器品牌列表](3.2.GetBrands-获取相应种类的遥控器品牌列表) | [下一页: 3.2.2.范例](SPOT-3.2.2.范例)

---

### 接口定义: GetBrands

| 类型                  | 定义               | 必须 | 描述                                                            |
|:--------------------|:-----------------|:---|:--------------------------------------------------------------|
| Interface Name      | GetBrands        |    | 获取相应种类的遥控器品牌列表                                                |
| Partial URL         | irapi.GetBrands  | Y  |                                                               |
| Content Type        | application/json | Y  |                                                               |
| HTTP Method         | HTTP POST        | Y  |                                                               |
| **Request Content** | **system**       |    |                                                               |
|                     | &emsp;`ver`      | Y  | 1.0                                                           |
|                     | &emsp;`lang`     | Y  | en                                                            |
|                     | &emsp;`sign`     | Y  | 签名值                                                           |
|                     | &emsp;`userid`   | Y  | 该接口不涉及用户操作, 这里的userid为固定值"10001", 签名时用到的usertoken也为固定值"10001" |
|                     | &emsp;`appkey`   | Y  | appkey                                                        |
|                     | &emsp;`did`      | O  | (可选)终端唯一id                                                    |
|                     | &emsp;`time`     | Y  | UTC时间戳, 自1970年1月1日起计算的时间, 单位为秒                                |
|                     | **method**       | Y  | GetBrands                                                     |
|                     | **params**       |    |                                                               |
|                     | &emsp;`category` | Y  | 遥控器的category，请查看GetCategory的返回消息说明                            |
|                     | **id**           | Y  | 消息id号                                                         |


---

← [上一页: 3.2.GetBrands 获取相应种类的遥控器品牌列表](3.2.GetBrands-获取相应种类的遥控器品牌列表) | [下一页: 3.2.2.范例](SPOT-3.2.2.范例)

[📋 返回目录](Home)