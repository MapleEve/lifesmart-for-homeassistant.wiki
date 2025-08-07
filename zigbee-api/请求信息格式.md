← [上一页: 2.1.2 范例](ZigBee-2.1.2-范例) | [下一页: 回复信息：](CloudAPI-回复信息格式)

---

### 请求信息：

```json
{
  "id": 10014,
  "method": "ZigBeeCtl",
  "system": {
    "ver": "1.0",
    "lang": "zh",
    "sign": "SIGN_XXXXXXXX",
    "userid": "1111111",
    "appkey": "APPKEY_XXXXXXXX",
    "did": "DID_XXXXXXXX",
    "time": 1541398596
  },
  "params": {
    "agt": "A3MAAABPADIQRzUwNTE5Mw",
    "act": "ListNodes"
  }
}
```

签名原始字符串为：

```
method:ZigBeeCtl,act:ListNodes,agt:A3MAAABPADIQRzUwNTE5Mw,time:1501151764,userid:111111,usertoken:USERTOKEN_XXXXXXXX,appkey:APPKEY_XXXXXXXX,apptoken:APPTOKEN_XXXXXXXX
```


---

← [上一页: 2.1.2 范例](ZigBee-2.1.2-范例) | [下一页: 回复信息：](CloudAPI-回复信息格式)

[📋 返回目录](Home)