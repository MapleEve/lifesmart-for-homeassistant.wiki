← [上一页: 3.10.2.范例](SPOT-3.10.2.范例) | [下一页: 3.11.1.JSON请求数据格式](SPOT-3.11.1.JSON请求数据格式)

---

## 3.11.SendRemotesKeys一次下发多遥控器多按键指令

### 3.11.1.JSON请求数据格式

| 类型                  | 定义                    | 必须 | 描述                           |
|:--------------------|:----------------------|:---|:-----------------------------|
| Interface Name      | SendRemotesKeys       |    | 单次向超级碗下发多个遥控器的多按键指令          |
| Partial URL         | irapi.SendRemotesKeys | Y  |                              |
| Content Type        | application/json      | Y  |                              |
| HTTP Method         | HTTP POST             | Y  |                              |
| **Request Content** | **system**            |    |                              |
|                     | &emsp;`ver`           | Y  | 1.0                          |
|                     | &emsp;`lang`          | Y  | en                           |
|                     | &emsp;`sign`          | Y  | 签名值                          |
|                     | &emsp;`userid`        | Y  | User ID                      |
|                     | &emsp;`appkey`        | Y  | appkey                       |
|                     | &emsp;`did`           | O  | (可选)终端唯一id                   |
|                     | &emsp;`time`          | Y  | UTC时间戳，自1970年1月1日起计算的时间，单位为秒 |
|                     | **method**            | Y  | SendRemotesKeys              |
|                     | **params**            |    |                              |
|                     | &emsp;`agt`           | Y  | 超级碗的agt，请查看EpGetAllAgts的返回消息 |
|                     | &emsp;`me`            | Y  | 超级碗的me，请查看EpGetAll的返回消息      |
|                     | &emsp;`keys`          | Y  | 遥控器信息和键值信息，多级表不参加签名          |
|                     | **id**                | Y  | 消息id号                        |

**【Notes】**

keys：填入需要发送的遥控器信息和按键信息，如：

```json
{
  "keys": [
    {
      "category": "tv",
      "brand": "changhong",
      "ai": "AI_IR_2735_1503631196",
      "delay": 1,
      "keys": [
        "POWER",
        "MENU"
      ]
    },
    {
      "category": "ac",
      "brand": "daikin",
      "ai": "AI_IR_2735_1503631219",
      "delay": 1.2,
      "key": "power",
      "power": 1,
      "mode": 0,
      "temp": 27,
      "wind": 2,
      "swing": 0
    },
    {
      "category": "fan",
      "brand": "灿坤",
      "ai": "AI_IR_2735_1503631206",
      "delay": 1,
      "keys": [
        "POWER",
        "WIND"
      ]
    }
  ]
}
```

1. keys中每一条列表项必须包含category(遥控器类型),brand(遥控器品牌),ai(遥控器ID)
2. category为ac是代表空调遥控器,必须含有key,power,mode,temp,wind,swing参数(参考SendACKeys)
3. 其它遥控器类型必须含有keys参数,keys为按键名列表,见附录
4. delay参数为每个键码之间的间隔时间,以确保下发时不会相互冲突，默认延时时间为0.8S

### 3.11.2.范例

• 我们假定：

- appkey为APPKEY_XXXXXXXX，实际需要填写真实数据
- apptoken为APPTOKEN_XXXXXXXX，实际需要填写真实数据
- usertoken为USERTOKEN_XXXXXXXX，实际需要填写真实数据
- sign为SIGN_XXXXXXXX，实际需要填写真实签名数据

• 请求地址：svrurl+PartialURL，例如：https://api.ilifesmart.com/app/irapi.SendRemotesKeys

• 请求信息：

```json
{
  "id": 957,
  "method": "SendRemotesKeys",
  "params": {
    "agt": "3MAAG1nYTAwMDA",
    "me": "2735",
    "keys": [
      {
        "category": "tv",
        "brand": "changhong",
        "ai": "AI_IR_2735_1503631196",
        "delay": 1,
        "keys": [
          "POWER",
          "MENU"
        ]
      },
      {
        "category": "ac",
        "brand": "daikin",
        "ai": "AI_IR_2735_1503631219",
        "delay": 1.2,
        "key": "power",
        "power": 1,
        "mode": 0,
        "temp": 27,
        "wind": 2,
        "swing": 0
      },
      {
        "category": "fan",
        "brand": "灿坤",
        "ai": "AI_IR_2735_1503631206",
        "delay": 1,
        "keys": [
          "POWER",
          "WIND"
        ]
      }
    ]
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

默认二级表不参与签名

```
method:SendRemotesKeys
agt:3MAAG1nYTAwMDA
me:2735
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

← [上一页: 3.10.2.范例](SPOT-3.10.2.范例) | [下一页: 3.11.1.JSON请求数据格式](SPOT-3.11.1.JSON请求数据格式)

[📋 返回目录](Home)