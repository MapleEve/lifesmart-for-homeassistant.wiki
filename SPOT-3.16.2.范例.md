← [上一页: 3.16.1.JSON请求数据格式](SPOT-3.16.1.JSON请求数据格式) | [下一页: 3.17.GetRemoteFeature 获取遥控器特性](3.17.GetRemoteFeature-获取遥控器特性)

---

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

← [上一页: 3.16.1.JSON请求数据格式](SPOT-3.16.1.JSON请求数据格式) | [下一页: 3.17.GetRemoteFeature 获取遥控器特性](3.17.GetRemoteFeature-获取遥控器特性)

[📋 返回目录](Home)