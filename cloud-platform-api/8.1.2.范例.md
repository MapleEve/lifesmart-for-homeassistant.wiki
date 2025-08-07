← [上一页: 8.1.1.JSON请求数据格式](CloudAPI-8.1.1.JSON请求数据格式) | [下一页: 8.2.删除用户](CloudAPI-8.2.删除用户)

---

# 8.1.2.范例

- 我们假定：

appkey为APPKEY_XXXXXXXX，实际需要填写真实数据；  
apptoken为APPTOKEN_XXXXXXXX，实际需要填写真实数据；  
sign为SIGN_XXXXXXXX，实际需要填写真实签名数据；

- 请求地址：

BaseURL + PartialURL,

BaseURL的选择，可能与您申请的应用 appkey 所拥有的区域权限有关，若出现接口错误信息形如：“app not existed"，请检查调用接口使用的
appkey 所有的区域权限（该信息可在开放平台上进行查看）。并参考附录2服务代号及地址对应表调整请求的BaseURL。

BaseURL的选择：具体服务器地址可参照：附录2 服务代号及地址对应表

例如：

`https://api.ilifesmart.com/app/auth.Registeruser`

##### 请求信息：

```json
{
  "id": 963,
  "method": "RegisterUser",
  "system": {
    "ver": "1.0",
    "lang": "en",
    "userid": "10001",
    "appkey": "APPKEY_xxxxxxxx",
    "time": 1447650170,
    "sign": "SIGN_xxxxxxxx"
  },
  "params": {
    "pwd": "password_xxx",
    "email": "d@d.com",
    "nick": "nickname_xxx"
  }
}
```

##### 签名原始字符串：

```
method:RegisterUser,email:d@d.com,nick:nickname_xxx,pwd:password_xxx,time:1447650170,userid:10001,usertoken:10001,appkey:APPKEY_XXXXXXXX,apptoken:APPTOKEN_XXXXXXXX
```

##### 回复信息：

```json
{
  "id": 963,
  "code": 0,
  "userid": "10010",
  "usertoken": "xxxxxxxx"
}
```


---

← [上一页: 8.1.1.JSON请求数据格式](CloudAPI-8.1.1.JSON请求数据格式) | [下一页: 8.2.删除用户](CloudAPI-8.2.删除用户)

[📋 返回目录](Home)