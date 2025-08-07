← [上一页: 7.3.1.JSON请求数据格式](CloudAPI-7.3.1.JSON请求数据格式) | [下一页: 7.4.WebSocket认证用户移除](7.4.WebSocket认证用户移除)

---

# 7.3.2.范例

- 我们假定：

appkey为APPKEY_XXXXXXXX，实际需要填写真实数据；  
apptoken为APPTOKEN_XXXXXXXX，实际需要填写真实数据；  
usertoken为USERTOKEN_XXXXXXXX，实际需要填写真实数据；  
sign为SIGN_XXXXXXXX，实际需要填写真实签名数据；

##### 请求信息：

```json
{
  "id": 957,
  "method": "WbAuth",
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

##### 签名原始字符串：

```
method:WbAuth, time:1447641115,userid:1111111, usertoken:UsERToKEN_xxxxxxxx, appkey:APPKEY_xxxxxxxx, apptoken:APPTOKEN_xxxxxxxx
```

回复信息：

```json
{
  "id": 957,
  "code": 0,
  "message": "success"
}
```


---

← [上一页: 7.3.1.JSON请求数据格式](CloudAPI-7.3.1.JSON请求数据格式) | [下一页: 7.4.WebSocket认证用户移除](7.4.WebSocket认证用户移除)

[📋 返回目录](Home)