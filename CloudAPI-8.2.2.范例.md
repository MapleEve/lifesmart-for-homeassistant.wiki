← [上一页: 8.2.1.JSON请求数据格式](CloudAPI-8.2.1.JSON请求数据格式) | [下一页: 附录1国家域名缩写以及服务提供映射](附录1国家域名缩写以及服务提供映射)

---

# 8.2.2.范例

- 我们假定：

appkey为APPKEY_XXXXXXXX，实际需要填写真实数据；  
apptoken为APPTOKEN_XXXXXXXX，实际需要填写真实数据；  
userid为USERID_XXXXXXXX，实际需要填写真实数据；  
usertoken为USERTOKEN_XXXXXXXX，实际需要填写真实数据；  
sign为SIGN_XXXXXXXX，实际需要填写真实签名数据；

- 请求地址：svrurl+PartialURL，例如：`https://api.ilifesmart.com/app/auth.Unregisteruser`

##### 请求信息：

```json
{
  "id": 963,
  "method": "UnregisterUser",
  "system": {
    "ver": "1.0",
    "lang": "en",
    "userid": "USERID_xxxxxxxx",
    "appkey": "APPKEY_xxxxxxxx",
    "time": 1447650170,
    "sign": "SIGN_xxxxxxxx"
  },
  "params": {}
}
```

##### 签名原始字符串：

```
method:UnregisterUser,time:1447650170,userid:UsERID_xxxxxxxx,usertoken:UsERToKEN_xxxxxxxx, appkey:APPKEY_xxxxxxxx,apptoken:APPTOKEN_XXXXXXXX
```

##### 回复信息：

```json
{
  "id": 963,
  "code": 0,
  "msg": "success"
}
```


---

← [上一页: 8.2.1.JSON请求数据格式](CloudAPI-8.2.1.JSON请求数据格式) | [下一页: 附录1国家域名缩写以及服务提供映射](附录1国家域名缩写以及服务提供映射)

[📋 返回目录](Home)