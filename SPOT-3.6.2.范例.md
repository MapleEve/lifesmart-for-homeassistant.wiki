← [上一页: 接口定义: DelRemote](SPOT-接口定义-DelRemote) | [下一页: 3.7.SetRemoteName 修改超级碗上遥控器的名称](3.7.SetRemoteName-修改超级碗上遥控器的名称)

---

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


---

← [上一页: 接口定义: DelRemote](SPOT-接口定义-DelRemote) | [下一页: 3.7.SetRemoteName 修改超级碗上遥控器的名称](3.7.SetRemoteName-修改超级碗上遥控器的名称)

[📋 返回目录](Home)