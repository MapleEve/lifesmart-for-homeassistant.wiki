← [上一页: 3.1 请求URL地址](CloudAPI-3.1-请求URL地址) | [下一页: 3.3 授权过程](CloudAPI-3.3-授权过程)

---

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


---

← [上一页: 3.1 请求URL地址](CloudAPI-3.1-请求URL地址) | [下一页: 3.3 授权过程](CloudAPI-3.3-授权过程)

[📋 返回目录](Home)