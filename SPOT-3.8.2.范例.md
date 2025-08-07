← [上一页: • idx和ai:](SPOT-idx和ai) | [下一页: 3.9.SendACKeys发送空调遥控器指令](3.9.SendACKeys发送空调遥控器指令)

---

### 3.8.2.范例

• 我们假定：

appkey为APPKEY_XXXXXXXX，实际需要填写真实数据;  
apptoken为APPTOKEN_XXXXXXXX，实际需要填写真实数据；  
usertoken为USERTOKEN_XXXXXXXX，实际需要填写真实数据；  
sign为SIGN_XXXXXXXX，实际需要填写真实签名数据；

• 请求地址：svrurl+PartialURL，例如：`https://api.ilifesmart.com/app/irapi.SendKeys`

• 请求信息：

```json
{
  "id": 957,
  "method": "SendKeys",
  "params": {
    "agt": "_3MAAG1nYTAwMDA",
    "me": "2718",
    "category": "tv",
    "brand": "tcl",
    "idx": "005.irxs",
    "keys": "[\"POWER\",\"1\",\"2\",\"3\"]"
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

若存在"ai"参数，则params为如下：

```json
{
  "params": {
    "agt": "_3MAAG1nYTAwMDA",
    "me": "2718",
    "category": "tv",
    "brand": "tcl",
    "ai": "AI_IR_2713_1477029095",
    "keys": "[\"POWER\",\"1\",\"2\",\"3\"]"
  }
}
```

• 签名原始字符串：

若采用idx方式：

```
method:SendKeys, agt:_3MAAG1nYTAwMDA, brand:tcl, category:tv, idx:005.irxs, keys:["POWER", "1", "2", "3"], me:2718, time:1470023215, userid:1111111, usertoken:USERTOKEN_xxxxxxxx, appkey:APPKEY_xxxxxxxx, apptoken:APPTOKEN_xxxxxxxx
```

若采用ai方式：

```
method:SendKeys, agt:_3MAAG1nYTAwMDA, ai:AI_IR_2713_1477029095, brand:tcl, category:tv, keys:["POWER", "1", "2", "3"], me:2718, time:1470023215, userid:1111111, usertoken:USERTOKEN_xxxxxxxx, appkey:APPKEY_xxxxxxxx, apptoken:APPTOKEN_xxxxxxxx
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

← [上一页: • idx和ai:](SPOT-idx和ai) | [下一页: 3.9.SendACKeys发送空调遥控器指令](3.9.SendACKeys发送空调遥控器指令)

[📋 返回目录](Home)