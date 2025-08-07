← [上一页: 3.13.2.范例](SPOT-3.13.2.范例) | [下一页: 3.14.1.JSON请求数据格式](SPOT-3.14.1.JSON请求数据格式)

---

## 3.14.SendCodes 超级碗发射红外码

### 3.14.1.JSON请求数据格式

| 类型                  | 定义               | 必须 | 描述                               |
|:--------------------|:-----------------|:---|:---------------------------------|
| Interface Name      | SendCodes        |    | 超级碗发射红外码                         |
| Partial URL         | irapi.SendCodes  | Y  |                                  |
| Content Type        | application/json | Y  |                                  |
| HTTP Method         | HTTP POST        | Y  |                                  |
| **Request Content** | **system**       |    |                                  |
|                     | &emsp;`ver`      | Y  | 1.0                              |
|                     | &emsp;`lang`     | Y  | en                               |
|                     | &emsp;`sign`     | Y  | 签名值                              |
|                     | &emsp;`userid`   | Y  | User ID                          |
|                     | &emsp;`appkey`   | Y  | appkey                           |
|                     | &emsp;`did`      | O  | (可选)终端唯一id                       |
|                     | &emsp;`time`     | Y  | UTC时间戳，自1970年1月1日起计算的时间，单位为秒     |
|                     | **method**       | Y  | SendCodes                        |
|                     | **params**       |    |                                  |
|                     | &emsp;`agt`      | Y  | 欲操作的超级碗的agt，请查看EpGetAllAgts的返回消息 |
|                     | &emsp;`me`       | Y  | 欲操作的超级碗的me，请查看EpGetAll的返回消息      |
|                     | &emsp;`keys`     | Y  | 红外码，需要列表转化成JSON格式字符串赋值给keys，参加签名 |
|                     | **id**           | Y  | 消息id号                            |

**提示：**keys：填入需要发送的一个或多个红外码，如：

```json
"keys": "[
{\"param\":{\"data\":\"018B4F0538016F4F3E57FF57FF7FFDD554FF0001AD8B0360014F6F0340C2\",\"type\":1}},
{\"param\":{\"data\":\"018B4F0538016F4F3E57FF57FF7FFDD554FF0001AD8B0360014F6F0340C2\",\"type\":1}},
{\"param\":{\"data\":\"018B4F0538016F4F3E57FF57FF7FFDD554FF0001AD8B0360014F6F0340C2\",\"type\":1}}
]"
```

### 3.14.2.范例

• 我们假定：

- appkey为APPKEY_XXXXXXXX，实际需要填写真实数据
- apptoken为APPTOKEN_XXXXXXXX，实际需要填写真实数据
- usertoken为USERTOKEN_XXXXXXXX，实际需要填写真实数据
- sign为SIGN_XXXXXXXX，实际需要填写真实签名数据

• 请求地址：svrurl+PartialURL，例如：https://api.ilifesmart.com/app/irapi.SendCodes

• 请求信息：

```json
{
  "id": 957,
  "method": "SendCodes",
  "params": {
    "agt": "3MAAG1nYTAwMDA",
    "me": "2718",
    "keys": "[{\"param\":{\"data\":\"018B4F0538016F4F3E57FF57FF7FFDD554FF0001AD8B0360014F6F0340C2\",\"type\":1}}]"
  },
  "system": {
    "ver": "1.0",
    "lang": "en",
    "userid": "1111111",
    "appkey": "APPKEY_xxxxxxxx",
    "time": 1447641115,
    "sign": "SIGN_xxxxxxxx"
  }
}
```

• 签名原始字符串：

```
method:SendCodes
agt:3MAAG1nYTAwMDA
keys:[{"param":{"data":"018B4F0538016F4F3E57FF57FF7FFDD554FF0001AD8B0360014F6F0340C2","type":1}}]
me:2718
time:1447641115
userid:1111111
usertoken:USERTOKEN_xxxxxxxx
appkey:APPKEY_xxxxxxxx
apptoken:APPTOKEN_xxxxxxxx
```

• 回复信息：

```json
{
  "code": 0,
  "id": 957,
  "message": "ok"
}
```


---

← [上一页: 3.13.2.范例](SPOT-3.13.2.范例) | [下一页: 3.14.1.JSON请求数据格式](SPOT-3.14.1.JSON请求数据格式)

[📋 返回目录](Home)