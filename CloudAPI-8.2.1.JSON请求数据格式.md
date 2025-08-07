← [上一页: 8.2.删除用户](CloudAPI-8.2.删除用户) | [下一页: 8.2.2.范例](CloudAPI-8.2.2.范例)

---

# 8.2.1.JSON请求数据格式

| 类型                  | 定义                  | 必须 | 描述                           |
|:--------------------|:--------------------|:---|:-----------------------------|
| Interface Name      | UnregisterUser      |    | 解除用户授权                       |
| Partial URL         | auth.UnregisterUser |    |                              |
| Content Type        | application/json    |    |                              |
| HTTP Method         | POST                |    |                              |
| **Request Content** | **system**          |    |                              |
|                     | &emsp;`ver`         | Y  | 1.0                          |
|                     | &emsp;`lang`        | Y  | en                           |
|                     | &emsp;`sign`        | Y  | 签名值                          |
|                     | &emsp;`userid`      | Y  | User ID                      |
|                     | &emsp;`appkey`      | Y  | appkey                       |
|                     | &emsp;`time`        | Y  | UTC时间戳，自1970年1月1日起计算的时间,单位为秒 |
|                     | **method**          | Y  | UnregisterUser               |
|                     | **params**          |    |                              |
|                     | **id**              | Y  | 消息id号                        |


---

← [上一页: 8.2.删除用户](CloudAPI-8.2.删除用户) | [下一页: 8.2.2.范例](CloudAPI-8.2.2.范例)

[📋 返回目录](Home)