← [上一页: 2.1 控制ZigBee设备(ZigBeeCtl)](2.1-控制ZigBee设备(ZigBeeCtl)) | [下一页: 2.1.2 范例](ZigBee-2.1.2-范例)

---

### 2.1.1 请求定义

| Type                | Definition       | Must | Description                                       |
|:--------------------|:-----------------|:-----|:--------------------------------------------------|
| Interface Name      | ZigBeeCtl        |      | 执行ZigBee设备相关操作                                    |
| Partial URL         | api.ZigBeeCtl    | Y    |                                                   |
| Data Format         | application/json | Y    |                                                   |
| Request Type        | HTTP POST        | Y    | 请求类型                                              |
| **Request Content** | **`id`**         | Y    | 消息id号                                             |
|                     | **`method`**     | Y    | ZigBeeCtl                                         |
|                     | **`system`**     |      | *系统级参数对象*                                         |
|                     | `ver`            | Y    | 1.0                                               |
|                     | `lang`           | Y    | en                                                |
|                     | `sign`           | Y    | 签名值                                               |
|                     | `userid`         | Y    | User ID                                           |
|                     | `appkey`         | Y    | appkey                                            |
|                     | `did`            | O    | (可选)终端唯一id。如果在授权时填入了，此处必须填入相同id                   |
|                     | `time`           | Y    | UTC时间戳, 自1970年1月1日起计算的时间, 单位为秒                    |
|                     | **`params`**     |      | *业务级参数对象*                                         |
|                     | `agt`            | Y    | 欲执行操作的智慧中心Id                                      |
|                     | `act`            | Y    | 动作名称                                              |
|                     | `actargs`        | O    | (可选)动作参数, 若操作不需参数则可不提供, 若提供则数据类型必须是JSON对象的序列化字符串。 |


---

← [上一页: 2.1 控制ZigBee设备(ZigBeeCtl)](2.1-控制ZigBee设备(ZigBeeCtl)) | [下一页: 2.1.2 范例](ZigBee-2.1.2-范例)

[📋 返回目录](Home)