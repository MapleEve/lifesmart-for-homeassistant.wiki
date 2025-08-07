← [上一页: 3.13.1.JSON请求数据格式](SPOT-3.13.1.JSON请求数据格式) | [下一页: 3.14.SendCodes 超级碗发射红外码](3.14.SendCodes-超级碗发射红外码)

---

### 3.13.2.范例

• 我们假定：

- appkey为APPKEY_XXXXXXXX，实际需要填写真实数据
- apptoken为APPTOKEN_XXXXXXXX，实际需要填写真实数据
- usertoken为USERTOKEN_XXXXXXXX，实际需要填写真实数据
- sign为SIGN_XXXXXXXX，实际需要填写真实签名数据

• 请求地址：svrurl+PartialURL，例如：https://api.ilifesmart.com/app/irapi.GetACCodes

• 请求信息：

```json
{
  "id": 957,
  "method": "GetACCodes",
  "params": {
    "category": "ac",
    "brand": "aux",
    "idx": "33.irxs",
    "key": "power",
    "power": 1,
    "mode": 1,
    "temp": 25,
    "wind": 3,
    "swing": 0
  },
  "system": {
    "ver": "1.0",
    "lang": "en",
    "userid": "10001",
    "appkey": "APPKEY_xxxxxxxx",
    "time": 1447641115,
    "sign": "SIGN_xxxxxxxx"
  }
}
```

• 签名原始字符串：

```
method:GetACCodes
brand:aux
category:ac
idx:33.irxs
key:power
mode:1
power:1
swing:0
temp:25
wind:3
time:1447641115
userid:10001
usertoken:10001
appkey:APPKEY_xxxxxxxx
apptoken:APPTOKEN_xxxxxxxx
```

• 回复信息：

```json
{
  "code": 0,
  "id": 957,
  "message": [
    {
      "params": {
        "category": "ac",
        "brand": "aux",
        "idx": "33.irxs",
        "key": "power",
        "power": 1,
        "mode": 1,
        "temp": 25,
        "wind": 3,
        "swing": 0
      },
      "codes": [
        {
          "data": "018B4F0538016F4F3E57FF57FD7FFFD554FF0001AD8B0360014F6F0340C2",
          "type": 1
        }
      ]
    }
  ]
}
```


---

← [上一页: 3.13.1.JSON请求数据格式](SPOT-3.13.1.JSON请求数据格式) | [下一页: 3.14.SendCodes 超级碗发射红外码](3.14.SendCodes-超级碗发射红外码)

[📋 返回目录](Home)