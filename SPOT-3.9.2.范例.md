← [上一页: 接口定义: SendACKeys](SPOT-接口定义-SendACKeys) | [下一页: 3.10.GetCustomKeys 获取自定义遥控器按键列表](3.10.GetCustomKeys-获取自定义遥控器按键列表)

---

### 3.9.2.范例

• 我们假定：

appkey为APPKEY_XXXXXXXX，实际需要填写真实数据；  
apptoken为APPTOKEN_XXXXXXXX，实际需要填写真实数据；  
usertoken为USERTOKEN_XXXXXXXX，实际需要填写真实数据；  
sign为SIGN_XXXXXXXX，实际需要填写真实签名数据；

• 请求地址：svrurl+PartialURL，例如：`https://api.ilifesmart.com/app/irapi.SendACKeys`

• 请求信息：

```json
{
  "id": 957,
  "method": "SendACKeys",
  "params": {
    "agt": "_3MAAG1nYTAwMDA",
    "me": "2718",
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
    "category": "ac",
    "brand": "aux",
    "ai": "AI_IR_2713_1477029095",
    "key": "power",
    "power": 1,
    "mode": 1,
    "temp": 25,
    "wind": 3,
    "swing": 0
  }
}
```

• 签名原始字符串：

若采用idx方式：

```
method:SendACKeys, agt:_3MAAG1nYTAwMDA, brand:aux, category:ac, idx:33.irxs, key:power, me:2718, mode:1, power:1, swing:0, temp:25, wind:3, time:1470026010, userid:1111111, usertoken:USERTOKEN_xxxxxxxx, appkey:APPKEY_xxxxxxxx, apptoken:APPTOKEN_xxxxxxxx
```

若采用ai方式：

```
method:SendACKeys, agt:_3MAAG1nYTAwMDA, ai:AI_IR_2713_1477029095, brand:aux, category:ac, key:power, me:2718, mode:1, power:1, swing:0, temp:25, wind:3, time:1470026010, userid:1111111, usertoken:USERTOKEN_xxxxxxxx, appkey:APPKEY_xxxxxxxx, apptoken:APPTOKEN_xxxxxxxx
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

← [上一页: 接口定义: SendACKeys](SPOT-接口定义-SendACKeys) | [下一页: 3.10.GetCustomKeys 获取自定义遥控器按键列表](3.10.GetCustomKeys-获取自定义遥控器按键列表)

[📋 返回目录](Home)