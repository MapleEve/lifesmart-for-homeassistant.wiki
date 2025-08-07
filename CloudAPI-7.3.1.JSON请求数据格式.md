← [上一页: 7.3.Websocket认证](CloudAPI-7.3.Websocket认证) | [下一页: 7.3.2.范例](CloudAPI-7.3.2.范例)

---

# 7.3.1.JSON请求数据格式

| 类型                  | 定义               | 必须 | 描述                              |
|:--------------------|:-----------------|:---|:--------------------------------|
| Interface Name      | WbAuth           |    | WebSocket认证                     |
| Content Type        | application/json |    |                                 |
| **Request Content** | **system**       |    |                                 |
|                     | &emsp;`ver`      | Y  | 1.0                             |
|                     | &emsp;`lang`     | Y  | en                              |
|                     | &emsp;`sign`     | Y  | 签名值                             |
|                     | &emsp;`userid`   | Y  | User ID                         |
|                     | &emsp;`appkey`   | Y  | appkey                          |
|                     | &emsp;`did`      | O  | (可选)终端唯一id。如果在授权时填入了，此处必须填入相同id |
|                     | &emsp;`time`     | Y  | UTC时间戳，自1970年1月1日起计算的时间，单位为秒    |
|                     | **method**       | Y  | WbAuth                          |
|                     | **id**           | Y  | 消息id号                           |


---

← [上一页: 7.3.Websocket认证](CloudAPI-7.3.Websocket认证) | [下一页: 7.3.2.范例](CloudAPI-7.3.2.范例)

[📋 返回目录](Home)