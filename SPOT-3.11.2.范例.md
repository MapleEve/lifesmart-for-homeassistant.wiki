← [上一页: 3.11.1.JSON请求数据格式](SPOT-3.11.1.JSON请求数据格式) | [下一页: 3.12.GetCodes 获取普通遥控器红外码](3.12.GetCodes-获取普通遥控器红外码)

---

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

← [上一页: 3.11.1.JSON请求数据格式](SPOT-3.11.1.JSON请求数据格式) | [下一页: 3.12.GetCodes 获取普通遥控器红外码](3.12.GetCodes-获取普通遥控器红外码)

[📋 返回目录](Home)