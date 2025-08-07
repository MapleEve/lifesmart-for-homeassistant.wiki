← [上一页: 2. 注册智能应用](CloudAPI-2.-注册智能应用) | [下一页: 3.1 请求URL地址](CloudAPI-3.1-请求URL地址)

---

# 3. 智能应用获取用户授权

## 3.1 请求URL地址

`https://api.ilifesmart.com/app/auth.authorize?id=***&appkey=***&time=***&auth_callback=***&did=***&sign=***&lang=zh`

## 3.2 请求参数

| 参数名           | 类型     | 备注                           |
|---------------|--------|------------------------------|
| id            | int    | 消息id，标识这条消息，调用成功后将原样返回       |
| appkey        | string | 智能应用申请时获得的appkey             |
| time          | int    | UTC时间戳，自1970年1月1日起计算的时间，单位为秒 |
| auth_callback | string | 授权成功后回调的URL                  |
| sign          | string | 签名值，签名算法见注解                  |
| did           | string | (可选)终端唯一id，当有多终端的时候用于区分终端    |
| lang          | string | 显示语言类型，当前支持zh,en,jp，默认为zh    |

**Note:**

- **time：** 时间戳，如果请求的时间与云服务平台时间相差5分钟以上，则该请求无效。

- **did：**
  终端设备id，用于标识当前使用设备。如果需要支持多终端访问时，则需要传递该参数，否则不需要传递该参数。【若授权的时候包含did值，则后续的api调用在使用授权获取的token的时候，其参数system.did的值必须等于授权的时候填写的did值】

- **sign：** 签名，生成算法如下：

    1. 签名原始串：`appkey=***&auth_callback=***&did=***&time=***&apptoken=***`
       （签名原始字符串除apptoken外其他字段按照字母顺序排序生成，如果有did，则进行签名，否则不填入）

    2. 将"签名原始串"进行MD5编码，并转化为32位的16进制小写字符串，作为签名值sign。

    3. 注意：lang不放入签名原始串，即不需要签名。

    4. MD5算法必须正确，可用下面字符串进行对比验证：

**签名原始串：**

```
appkey=1111111111&auth_callback=http://localhost:8080/CallBack.ashx&time=1445307713&apptoken=ABCDEFGHIJKLMNOPQRSTUVWXYZ
```

**签名值sign应该为：** `0972888fac34d1d151e4433c9dc7a102`

请求URL服务地址 api.ilifesmart.com 并不是唯一，若明确为其它区域的应用，可以直接使用其它区域的URL地址，例如一个欧洲区域的应用，可以直接使用
api.eur.ilifesmart.com 服务地址，当前也可以仍旧使用 api.ilifesmart.com 服务地址完成应用授权，但之后的api调用必须使用授权返回的svrurl做为服务地址。

具体服务地址列表请参考附录2服务代号及地址对应表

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

← [上一页: 2. 注册智能应用](CloudAPI-2.-注册智能应用) | [下一页: 3.1 请求URL地址](CloudAPI-3.1-请求URL地址)

[📋 返回目录](Home)