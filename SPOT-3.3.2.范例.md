← [上一页: 接口定义: GetRemoteIdxs](SPOT-接口定义-GetRemoteIdxs) | [下一页: 3.4.GetRemoteList 获取超级碗上的遥控器列表](3.4.GetRemoteList-获取超级碗上的遥控器列表)

---

### 3.3.2.范例

• 我们假定：

appkey为APPKEY_XXXXXXXX，实际需要填写真实数据；  
apptoken为APPTOKEN_XXXXXXXX，实际需要填写真实数据；  
sign为SIGN_XXXXXXXX，实际需要填写真实签名数据；

• 请求地址：svrurl+PartialURL，例如：`https://api.ilifesmart.com/app/irapi.GetRemoteIdxs`

• 请求信息：

```json
{
  "id": 957,
  "method": "GetRemoteIdxs",
  "params": {
    "category": "tv",
    "brand": "tcl"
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
method:GetRemoteIdxs, brand:tcl, category:tv, time:1447641115, userid:10001, usertoken:10001, appkey:APPKEY_xxxxxxxx, apptoken:APPTOKEN_xxxxxxxx
``` 

• 回复信息：

```json
{
  "code": 0,
  "id": 957,
  "message": {
    "data": [
      "186.irxs",
      "205.irxs",
      "066.irxs",
      "..."
    ],
    "params": {
      "category": "tv",
      "brand": "tcl"
    }
  }
}
```


---

← [上一页: 接口定义: GetRemoteIdxs](SPOT-接口定义-GetRemoteIdxs) | [下一页: 3.4.GetRemoteList 获取超级碗上的遥控器列表](3.4.GetRemoteList-获取超级碗上的遥控器列表)

[📋 返回目录](Home)