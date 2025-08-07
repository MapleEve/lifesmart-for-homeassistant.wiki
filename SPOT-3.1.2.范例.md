← [上一页: 接口定义: GetCategory](SPOT-接口定义-GetCategory) | [下一页: 提示：类型说明](SPOT-提示类型说明)

---

### 3.1.2.范例

• 我们假定：

appkey为APPKEY_XXXXXXXX，实际需要填写真实数据；  
apptoken为APPTOKEN_XXXXXXXX，实际需要填写真实数据；  
sign为SIGN_xXXXXXXX, 实际需要填写真实签名数据；

• 请求地址：svrurl+PartialURL，例如：`https://api.ilifesmart.com/app/irapi.Getcategory`

• 请求信息：

```json
{
  "id": 957,
  "method": "GetCategory",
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
method:GetCategory, time:1447641115, userid:10001, usertoken:10001, appkey:APPKEY_xxxxxxxX, apptoken:APPTOKEN_xxxxxxxX
```

回复信息：   
`{ "id": 957, "code": 0, "message":["ac","acl","box","stb","tv",…]`


---

← [上一页: 接口定义: GetCategory](SPOT-接口定义-GetCategory) | [下一页: 提示：类型说明](SPOT-提示类型说明)

[📋 返回目录](Home)