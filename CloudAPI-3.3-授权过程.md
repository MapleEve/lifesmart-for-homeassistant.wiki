← [上一页: 3.2 请求参数](CloudAPI-3.2-请求参数) | [下一页: 3.4 usertoken更新](CloudAPI-3.4-usertoken更新)

---

## 3.3 授权过程

点击授权之后页面跳转到URL提供的 auth_callback 的URL链接，URL中带有userid和usertoken等参数。智能应用端需要能读取到URL中的usertoken等内容，执行后续操作。

授权成功返回范例：

```json
{
  "code": "success",
  "userid": "YOUR_USERID",
  "usertoken": "YOUR_TOKEN",
  "expiredtime": YOUR_EXPIRED_TIME,
  "rgn": "USER_RGN",
  "svrurl": "USER_SERVERURL",
  "svrrgnid": "USER_SERVER_RGNID"
}
```

授权失败返回范例：

```json
{
  "code": "error",
  "message": "ERR_MESSAGE"
}
```

| 属性名         | 类型     | 描述                                                                                                            |
|-------------|--------|---------------------------------------------------------------------------------------------------------------|
| id          | int    | 消息id号，为授权URL时传入数据                                                                                             |
| userid      | string | 用户id                                                                                                          |
| usertoken   | string | 用户授权token                                                                                                     |
| expiredtime | int    | Token失效过期时间，UTC时间戳，自1970年1月1日起计算的时间，单位为秒                                                                      |
| svrurl      | string | API服务地址。我们支持多区域多服务，不同用户的数据分布在不同的服务上面，该服务URL确定操作该用户数据需要访问的服务地址，调用API操作用户数据的时候请务必以该属性返回的URL地址为准，否则可能不能正确访问用户数据。 |
| svrrgnid    | string | 用户所在区域ID，例如 \"GS\"，由于支持多区域，不同用户的所在区域可能会不同，该属性标识用户当前所在区域。                                                      |


---

← [上一页: 3.2 请求参数](CloudAPI-3.2-请求参数) | [下一页: 3.4 usertoken更新](CloudAPI-3.4-usertoken更新)

[📋 返回目录](Home)