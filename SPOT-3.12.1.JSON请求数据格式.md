← [上一页: 3.12.GetCodes 获取普通遥控器红外码](3.12.GetCodes-获取普通遥控器红外码) | [下一页: 3.12.2.范例](SPOT-3.12.2.范例)

---

### 3.12.1.JSON请求数据格式

| 类型                  | 定义               | 必须 | 描述                                                          |
|:--------------------|:-----------------|:---|:------------------------------------------------------------|
| Interface Name      | GetCodes         |    | 获取普通遥控器红外码                                                  |
| Partial URL         | irapi.GetCodes   | Y  |                                                             |
| Content Type        | application/json | Y  |                                                             |
| HTTP Method         | HTTP POST        | Y  |                                                             |
| **Request Content** | **system**       |    |                                                             |
|                     | &emsp;`ver`      | Y  | 1.0                                                         |
|                     | &emsp;`lang`     | Y  | en                                                          |
|                     | &emsp;`sign`     | Y  | 签名值                                                         |
|                     | &emsp;`userid`   | Y  | 该接口不涉及用户操作，这里的userid为固定值"10001"，签名时用到的usertoken也为固定值"10001" |
|                     | &emsp;`appkey`   | Y  | appkey                                                      |
|                     | &emsp;`did`      | O  | (可选)终端唯一id                                                  |
|                     | &emsp;`time`     | Y  | UTC时间戳，自1970年1月1日起计算的时间，单位为秒                                |
|                     | **method**       | Y  | GetCodes                                                    |
|                     | **params**       |    |                                                             |
|                     | &emsp;`category` | Y  | 欲查询的遥控器的category，请查看GetCategory的返回消息                        |
|                     | &emsp;`brand`    | Y  | 欲查询的遥控器的brand，请查看GetBrands的返回消息                             |
|                     | &emsp;`idx`      | Y  | 欲查询的遥控器的idx，请查看GetRemoteIdxs的返回消息                           |
|                     | &emsp;`keys`     | Y  | 相应遥控器的键值，需要列表转化成Json格式字符串赋值给keys，参加签名                       |
|                     | **id**           | Y  | 消息id号                                                       |

**【Notes】**

keys：相应遥控器的按键键值

输入格式为：

```json
"params": {
"category": "tv",
"brand": "tcl",
"idx": "005.irxs",
"keys": "[\"POWER\",\"1\",\"2\",\"3\"]"
}
```

若"keys"为空，即：

```json
"params": {
"category": "tv",
"brand": "tcl",
"idx": "005.irxs"
}
```

那么GetCodes将返回所有按键的红外码，具体按键表请查看附录。


---

← [上一页: 3.12.GetCodes 获取普通遥控器红外码](3.12.GetCodes-获取普通遥控器红外码) | [下一页: 3.12.2.范例](SPOT-3.12.2.范例)

[📋 返回目录](Home)