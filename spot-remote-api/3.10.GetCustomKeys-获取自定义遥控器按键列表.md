← [上一页: 3.9.2.范例](SPOT-3.9.2.范例) | [下一页: 接口定义: GetCustomKeys](SPOT-接口定义-GetCustomKeys)

---

## 3.10.GetCustomKeys 获取自定义遥控器按键列表

### 3.10.1.JSON请求数据格式

### 接口定义: GetCustomKeys

| 类型                  | 定义                  | 必须 | 描述                                      |
|:--------------------|:--------------------|:---|:----------------------------------------|
| Interface Name      | GetCustomKeys       |    | 获取自定义遥控器按键列表                            |
| Partial URL         | irapi.GetCustomKeys | Y  |                                         |
| Content Type        | application/json    | Y  |                                         |
| HTTP Method         | HTTP POST           | Y  |                                         |
| **Request Content** | **system**          |    |                                         |
|                     | &emsp;`ver`         | Y  | 1.0                                     |
|                     | &emsp;`lang`        | Y  | en                                      |
|                     | &emsp;`sign`        | Y  | 签名值                                     |
|                     | &emsp;`userid`      | Y  | User ID                                 |
|                     | &emsp;`appkey`      | Y  | appkey                                  |
|                     | &emsp;`did`         | O  | (可选)终端唯一id                              |
|                     | &emsp;`time`        | Y  | UTC时间戳，自1970年1月1日起计算的时间，单位为秒            |
|                     | **method**          | Y  | GetCustomKeys                           |
|                     | **params**          |    |                                         |
|                     | &emsp;`agt`         | Y  | 超级碗的agt，请查看EpGetAllAgts的返回消息            |
|                     | &emsp;`ai`          | Y  | 超级碗上已创建的自定义遥控器的id，请查看GetRemoteList的返回消息 |
|                     | &emsp;`category`    | Y  | 遥控器的category，请查看GetRemoteList的返回消息      |
|                     | &emsp;`brand`       | Y  | 遥控器的brand，请查看GetRemoteList的返回消息         |
|                     | **id**              | Y  | 消息id号                                   |

### 3.10.2.范例

• 我们假定：

appkey为APPKEY_XXXXXXXX，实际需要填写真实数据；  
apptoken为APPTOKEN_XXXXXXXX，实际需要填写真实数据；  
usertoken为USERTOKEN_XXXXXXXX，实际需要填写真实数据；  
sign为SIGN_XXXXXXXX，实际需要填写真实签名数据；

• 请求地址：svrurl+PartialURL，例如：`https://api.ilifesmart.com/app/irapi.GetCustomKeys`

• 请求信息：

```json
{
  "id": 957,
  "method": "GetCustomKeys",
  "params": {
    "agt": "_3MAAG1nYTAwMDA",
    "ai": "AI_IR_2713_1477029095",
    "category": "custom",
    "brand": "custom"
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
method:GetCustomKeys, agt:_3MAAG1nYTAwMDA, ai:AI_IR_2713_1477029095, brand:custom, category:custom, time:1470028470, userid:1111111, usertoken:USERTOKEN_xxxxxxxx, appkey:APPKEY_xxxxxxxx, apptoken:APPTOKEN_xxxxxxxx
```

• 回复信息：

```json
{
  "code": 0,
  "id": 957,
  "message": {
    "params": {
      "agt": "_3MAAG1nYTAwMDA",
      "ai": "AI_IR_2713_1477029095",
      "category": "custom",
      "brand": "custom"
    },
    "data": {
      "gh": "cs_3",
      "g": "cs_2"
    }
  }
}
```

提示：该接口用于已有自定义遥控器按键列表的获取，调用过程如下：  
1．调用GetRemoteList接口获取到遥控器ai;  
2．调用GetCustomKeys接口获取自定义遥控器按键列表，返回值的data数据为按键列表，如上例："gh"为设置的按键名，"CS_3"
为按键key名；  
3．调用sendKeys接口，将获取到的按键key名所代表的红外码发送。

### 3.10.1.JSON请求数据格式


---

← [上一页: 3.9.2.范例](SPOT-3.9.2.范例) | [下一页: 接口定义: GetCustomKeys](SPOT-接口定义-GetCustomKeys)

[📋 返回目录](Home)