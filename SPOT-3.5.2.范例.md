← [上一页: 接口定义: AddRemote](SPOT-接口定义-AddRemote) | [下一页: 3.6. DelRemote 从超级碗删除遥控器](3.6.-DelRemote-从超级碗删除遥控器)

---

### 3.5.2.范例

• 我们假定：

appkey为APPKEY_XXXXXXXX，实际需要填写真实数据；  
apptoken为APPTOKEN_XXXXXXXX，实际需要填写真实数据；  
usertoken为USERTOKEN_XXXXXXXX，实际需要填写真实数据；  
sign为SIGN_XXXXXXXX，实际需要填写真实签名数据；

• 请求地址：svrurl+PartialURL，例如：`https://api.ilifesmart.com/app/irapi.AddRemote`

• 请求信息：

```json
{
  "id": 957,
  "method": "AddRemote",
  "params": {
    "agt": "_3MAAG1nYTAwMDA",
    "me": "2718",
    "category": "tv",
    "brand": "tcl",
    "idx": "005.irxs",
    "name": "TCLRemote"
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
method:AddRemote, agt:_3MAAG1nYTAwMDA, brand:tcl, category:tv, idx:005.irxs, me:2718, name:TCLRemote, time:1447641115, userid:1111111, usertoken:USERTOKEN_xxxxxxxx, appkey:APPKEY_xxxxxxxx, apptoken:APPTOKEN_xxxxxxxx
```

• 回复信息：

```json
{
  "code": 0,
  "id": 957,
  "message": "AI_IR_2718_1470028017"
}
```

注意：若执行命令成功也即code等于o，则返回的message信息是创建的遥控器的ID。


---

← [上一页: 接口定义: AddRemote](SPOT-接口定义-AddRemote) | [下一页: 3.6. DelRemote 从超级碗删除遥控器](3.6.-DelRemote-从超级碗删除遥控器)

[📋 返回目录](Home)