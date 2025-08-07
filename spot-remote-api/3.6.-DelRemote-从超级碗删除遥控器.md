← [上一页: 3.5.2.范例](SPOT-3.5.2.范例) | [下一页: 接口定义: DelRemote](SPOT-接口定义-DelRemote)

---

## 3.6. DelRemote 从超级碗删除遥控器

### 3.6.1.JSON请求数据格式

### 接口定义: DelRemote

| 类型                  | 定义               | 必须 | 描述                               |
|:--------------------|:-----------------|:---|:---------------------------------|
| Interface Name      | DelRemote        |    | 从超级碗删除遥控器                        |
| Partial URL         | irapi.DelRemote  | Y  |                                  |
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
|                     | **method**       | Y  | DelRemote                        |
|                     | **params**       |    |                                  |
|                     | &emsp;`agt`      | Y  | 欲操作的超级碗的agt，请查看EpGetAllAgts的返回消息 |
|                     | &emsp;`id`       | Y  | 欲删除的遥控器的id，请查看GetRemoteList的返回消息 |
|                     | **id**           | Y  | 消息id号                            |

### 3.6.2.范例

• 我们假定：

appkey为APPKEY_XXXXXXXX，实际需要填写真实数据；  
apptoken为APPTOKEN_XXXXXXXX，实际需要填写真实数据；  
usertoken为USERTOKEN_XXXXXXXX，实际需要填写真实数据；  
sign为SIGN_XXXXXXXX，实际需要填写真实签名数据；

• 请求地址：svrurl+PartialURL，例如：`https://api.ilifesmart.com/app/irapi.DelRemote`

• 请求信息：

```json
{
  "id": 957,
  "method": "DelRemote",
  "params": {
    "agt": "_3MAAG1nYTAwMDA",
    "id": "AI_IR_2718_1470028017"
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
method:DelRemote, agt:_3MAAG1nYTAwMDA, id:AI_IR_2718_1470028017, time:1447641115, userid:1111111, usertoken:USERTOKEN_xxxxxxxx, appkey:APPKEY_xxxxxxxx, apptoken:APPTOKEN_xxxxxxxx
```

• 回复信息：

```json
{
  "code": 0,
  "id": 957,
  "message": "ok"
}
```

### 3.6.1.JSON请求数据格式


---

← [上一页: 3.5.2.范例](SPOT-3.5.2.范例) | [下一页: 接口定义: DelRemote](SPOT-接口定义-DelRemote)

[📋 返回目录](Home)