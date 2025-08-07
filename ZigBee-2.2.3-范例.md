← [上一页: 2.2.2 扩展参数(optarg)说明](2.2.2-扩展参数(optarg)说明) | [下一页: 2.3 移除ZigBee设备(EpRemove)扩展说明](2.3-移除ZigBee设备(EpRemove)扩展说明)

---

### 2.2.3 范例

#### 我们假定：

appkey为APPKEY_XXXXXXXX，实际需要填写真实数据；  
apptoken为APPTOKEN_XXXXXXXX，实际需要填写真实数据；  
usertoken为USERTOKEN_XXXXXXXX，实际需要填写真实数据；  
did为DID_XXXXXXXX，实际需要填写真实数据；  
sign为SIGN_XXXXXXXX，实际需要填写真实签名数据；

请求地址：

svrurl+PartialURL(svrurl以实际用户所在区域SvcURL为准)，例如：

https://{your-region-api-service}/app/api.EpAdd

#### 请求信息：

```json
{
  "id": 10014,
  "method": "EpAdd",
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
    "optarg": "{\"cls\": \"ZG\", \"exarg\": {\"period\": 60}}"
  }
}
```

签名原始字符串为：

method:EpAdd,agt:A3MAAABPADIQRzUwNTE5Mw,optarg:`{"cls":"ZG","exarg": {"period":60}}`,time:1501151764,userid:
111111,usertoken:USERTOKEN_XXXXXXXX ,appkey:APPKEY_XXXXXXXX,apptoken:APPTOKEN_XXXXXXXX

回复信息：

若执行成功则返回：

```json
{
  "id": 10014,
  "code": 0,
  "message": {
    "me": "6df0",
    "zg_nodeid": 14537
  }
}
```

若失败则返回：

```json
{
  "id": 10014,
  "code": "ErrCode",
  "message": "ErrMessage"
}
```

zg_nodeid 标识新创建的ZigBee设备的nodeId属性。


---

← [上一页: 2.2.2 扩展参数(optarg)说明](2.2.2-扩展参数(optarg)说明) | [下一页: 2.3 移除ZigBee设备(EpRemove)扩展说明](2.3-移除ZigBee设备(EpRemove)扩展说明)

[📋 返回目录](Home)