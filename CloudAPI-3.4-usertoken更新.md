← [上一页: 3.3 授权过程](CloudAPI-3.3-授权过程) | [下一页: 4. 智能应用API](ZigBee-4.-智能应用API)

---

## 3.4 usertoken更新

usertoken必须在失效时间之前更新，否则就必须重新进行用户授权。

a）令牌刷新地址：用户所在 svrurl + /auth.refreshtoken
例如：用户A授权成功后所获得的svrurl = \"
`https://api.ilifesmart.com/app/`\"，那么用户A的令牌刷新地址为：`https://api.ilifesmart.com/app/auth.refreshtoken`

b）HTTP请求为POST方式，内容为JSON格式

c）请求参数：

| 参数名    | 类型     | 备注                           |
|--------|--------|------------------------------|
| id     | int    | 消息id号，调用成功后将原样返回             |
| appkey | string | 智能应用申请时获得的appkey             |
| time   | int    | UTC时间戳，自1970年1月1日起计算的时间，单位为秒 |
| userid | string | 获取授权时得到的用户id                 |
| did    | string | (可选)终端唯一id                   |
| sign   | string | 签名值，签名算法见注解                  |

d) 签名原始串：appkey=***&did=***&time=***&userid=***&apptoken=***&usertoken=***
（签名原始字符串除apptoken和usertoken外其他字段按照字母顺序排序生成）

- usertoken为授权时获取的usertoken

e) 签名算法与授权一样

f) 调用成功后返回如下信息（JSON格式）：

| 属性名         | 类型     | 描述                                       |
|-------------|--------|------------------------------------------|
| id          | int    | 消息id号，为授权请求时传入的数据                        |
| code        | string | 0：成功；其他：错误码                              |
| message     | string | 如果code等于0，则为空，否则返回错误信息                   |
| userid      | string | 用户id                                     |
| usertoken   | string | 用户授权token                                |
| expiredtime | int    | Token失效过期时间，UTC时间戳，自1970年1月1日起计算的时间，单位为秒 |

g) 范例如下：

- 我们假定：

appkey为APPKEY_XXXXXXXX，实际需要填写真实数据；  
apptoken为APPTOKEN_XXXXXXXX，实际需要填写真实数据；  
usertoken为USERTOKEN_XXXXXXXX，实际需要填写真实数据；  
sign为SIGN_XXXXXXXX，实际需要填写真实签名数据；

##### 请求信息：

```json
{
  "appkey": "APPKEY_xxxxxxxx",
  "time": 1445307713,
  "userid": "1111111",
  "sign": "SIGN_xxxxxxxx",
  "id": 12345
}
```

##### 签名原始字符串：

```
appkey=APPKEY_xxxxxxxx&time=1445307713&userid=1111111&apptoken=APPTOKEN_xxxxxxxx&usertoken=USERTOKEN_XXXXXXXX
```

##### 回复信息：

```json
{
  "code": 0,
  "message": "",
  "id": 12345,
  "userid": "1111111",
  "usertoken": "NEW_USERTOKEN_YYYYYYYY",
  "expiredtime": 1445955713
}
```


---

← [上一页: 3.3 授权过程](CloudAPI-3.3-授权过程) | [下一页: 4. 智能应用API](ZigBee-4.-智能应用API)

[📋 返回目录](Home)