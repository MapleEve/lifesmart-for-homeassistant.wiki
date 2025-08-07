← [上一页: 3.15.2.范例](SPOT-3.15.2.范例) | [下一页: 3.16.1.JSON请求数据格式](SPOT-3.16.1.JSON请求数据格式)

---

## 3.16.GetACRemoteState 获取空调遥控器当前设置

### 3.16.1.JSON请求数据格式

| Type                | Definition             | Must | Description                      |
|---------------------|------------------------|------|----------------------------------|
| Interface Name      | GetACRemoteState       |      | 获取空调遥控器当前设置                      |
| Partial URL         | irapi.GetACRemoteState | Y    |                                  |
| Content Type        | application/json       | Y    |                                  |
| HTTP Method         | HTTP POST              | Y    |                                  |
| **Request Content** | **system**             |      |                                  |
|                     | &emsp;`ver`            | Y    | 1.0                              |
|                     | &emsp;`lang`           | Y    | en                               |
|                     | &emsp;`sign`           | Y    | 签名值                              |
|                     | &emsp;`userid`         | Y    | User ID                          |
|                     | &emsp;`appkey`         | Y    | appkey                           |
|                     | &emsp;`did`            | O    | (可选)终端唯一id                       |
|                     | &emsp;`time`           | Y    | UTC时间戳，自1970年1月1日起计算的时间，单位为秒     |
|                     | **method**             | Y    | GetACRemoteState                 |
|                     | **params**             |      |                                  |
|                     | &emsp;`agt`            | Y    | 欲操作的超级碗的agt，请查看EpGetAllAgts的返回消息 |
|                     | &emsp;`ai`             | Y    | 欲查询的遥控器的id，请查看GetRemoteList的返回消息 |
|                     | **id**                 | Y    | 消息id号                            |

### 3.16.2.范例

• 我们假定：

- appkey为APPKEY_XXXXXXXX，实际需要填写真实数据
- apptoken为APPTOKEN_XXXXXXXX，实际需要填写真实数据
- usertoken为USERTOKEN_XXXXXXXX，实际需要填写真实数据
- sign为SIGN_XXXXXXXX，实际需要填写真实签名数据

• 请求地址：svrurl+PartialURL，例如：https://api.ilifesmart.com/app/irapi.GetACRemoteState

• 请求信息：

```json
{
  "id": 957,
  "method": "GetACRemoteState",
  "params": {
    "agt": "A3EAAABtAEwQRzxxxxxxxx",
    "ai": "AI_IR_2d14_1537154656"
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
method:GetACRemoteState
agt:A3EAAABtAEwQRzxxxxxxxx
ai:AI_IR_2d14_1537154656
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
  "message": {
    "wind": 1,
    "swing": 0,
    "temp": 25,
    "mode": 1,
    "key": "temp",
    "power": 0,
    "keyDetail": "TEMP_DOWN"
  }
}
```


---

← [上一页: 3.15.2.范例](SPOT-3.15.2.范例) | [下一页: 3.16.1.JSON请求数据格式](SPOT-3.16.1.JSON请求数据格式)

[📋 返回目录](Home)