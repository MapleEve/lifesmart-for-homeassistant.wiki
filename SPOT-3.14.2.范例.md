← [上一页: 3.14.1.JSON请求数据格式](SPOT-3.14.1.JSON请求数据格式) | [下一页: 3.15.GetRemote 获取超级碗上的遥控器信息](3.15.GetRemote-获取超级碗上的遥控器信息)

---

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

← [上一页: 3.14.1.JSON请求数据格式](SPOT-3.14.1.JSON请求数据格式) | [下一页: 3.15.GetRemote 获取超级碗上的遥控器信息](3.15.GetRemote-获取超级碗上的遥控器信息)

[📋 返回目录](Home)