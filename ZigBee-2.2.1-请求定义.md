← [上一页: 2.2 添加ZigBee设备(EpAdd)扩展说明](2.2-添加ZigBee设备(EpAdd)扩展说明) | [下一页: 2.2.2 扩展参数(optarg)说明](2.2.2-扩展参数(optarg)说明)

---

### 2.2.1 请求定义

| Type                | Definition       | Must | Description                                      |
|:--------------------|:-----------------|:-----|:-------------------------------------------------|
| Interface Name      | EpAdd            |      | 添加zigBee设备                                       |
| Partial URL         | api.EpAdd        | Y    |                                                  |
| Data Format         | application/json | Y    |                                                  |
| Request Type        | HTTP POST        | Y    | 请求类型                                             |
| **Request Content** | **system**       |      |                                                  |
|                     | `ver`            | Y    | 1.0                                              |
|                     | `lang`           | Y    | en                                               |
|                     | `sign`           | Y    | 签名值                                              |
|                     | `userid`         | Y    | User ID                                          |
|                     | `appkey`         | Y    | appkey                                           |
|                     | `did`            | O    | (可选)终端唯一id。如果在授权时填入了，此处必须填入相同id                  |
|                     | `time`           | Y    | UTC时间戳，自1970年1月1日起计算的时间，单位为秒                     |
|                     | **method**       | Y    | EpAdd                                            |
|                     | **params**       |      |                                                  |
|                     | `agt`            | Y    | 添加到的智慧中心Id                                       |
|                     | `optarg`         | O    | 添加设备额外参数，这是一个可选的、高级的选项。见后面描述。数据类型是JSON对象的序列化字符串。 |
|                     | **id**           | Y    | 消息id号                                            |


---

← [上一页: 2.2 添加ZigBee设备(EpAdd)扩展说明](2.2-添加ZigBee设备(EpAdd)扩展说明) | [下一页: 2.2.2 扩展参数(optarg)说明](2.2.2-扩展参数(optarg)说明)

[📋 返回目录](Home)