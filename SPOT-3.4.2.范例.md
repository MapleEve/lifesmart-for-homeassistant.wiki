← [上一页: 接口定义: GetRemoteList](SPOT-接口定义-GetRemoteList) | [下一页: 3.5.AddRemote 添加遥控器到超级碗](3.5.AddRemote-添加遥控器到超级碗)

---

### 3.4.2.范例

• 我们假定：

appkey为APPKEY_XXXXXXXX，实际需要填写真实数据；  
apptoken为APPTOKEN_XXXXXXXX，实际需要填写真实数据；  
usertoken为USERTOKEN_XXXXXXXX，实际需要填写真实数据；  
sign为SIGN_XXXXXXXX，实际需要填写真实签名数据；

• 请求地址：svrurl+PartialURL，例如：`https://api.ilifesmart.com/app/irapi.GetRemoteList`

• 请求信息：

```json
{
  "id": 957,
  "method": "GetRemoteList",
  "params": {
    "agt": "_3MAAG1nYTAwMDA"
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
method:GetRemoteList, agt:_3MAAG1nYTAwMDA, time:1447641115, userid:1111111, usertoken:USERTOKEN_xxxxxxxx, appkey:APPKEY_xxxxxxxx, apptoken:APPTOKEN_xxxxxxxx
```

• 回复信息：

```json
{
  "code": 0,
  "id": 957,
  "message": {
    "AI_IR_2718_1470020360": {
      "category": "box",
      "brand": "apple",
      "name": "Apple Box RC",
      "ts": 1470020360
    },
    "AI_IR_2718_1470020405": {
      "category": "tv",
      "brand": "tcl",
      "name": "TCL Remote",
      "ts": 1470020405
    },
    "AI_IR_2718_1470027934": {
      "category": "tv",
      "brand": "tcl",
      "name": "TCL Remote",
      "ts": 1470027934,
      "ext_loc": "{\"key\":\"Ls\",\"location\":\"HangZhou\"}"
    }
  }
}
```

提示：若存在ext_loc属性则将返回ext_loc属性值。


---

← [上一页: 接口定义: GetRemoteList](SPOT-接口定义-GetRemoteList) | [下一页: 3.5.AddRemote 添加遥控器到超级碗](3.5.AddRemote-添加遥控器到超级碗)

[📋 返回目录](Home)