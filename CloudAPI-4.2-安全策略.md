← [上一页: 4.1.4 应答JSON格式](CloudAPI-4.1.4-应答JSON格式) | [下一页: 4.2.1 签名算法](CloudAPI-4.2.1-签名算法)

---

## 4.2 安全策略

为保障与云平台间的通讯安全，本协议要求所有通过 HTTPS 交互的请求必须携带请求源的签名信息，签名值作为 sign 存储在 HTTPS 请求的
system 参数集合中。

云平台首先会检查 HTTPS 请求中携带的 time 时间戳信息，如果与云平台系统时间差异大于 5
分钟，则视为无效的请求包，返回错误码。在时间戳检查正常的情况下，按照云平台统一的算法校验sign 签名值，只有当签名值一致时，才接收
HTTPS 请求。

为实现上述安全机制，智能应用必须为其管理的设备和应用申请对应的 appkey 及 apptoken，申请方法见 智能应用注册。

### 4.2.1 签名算法

完成签名算法，需要如下两个步骤：

1.收集签名原始串，"签名原始串"=method+params参数集合字串(将所有字段按升序排列后，依次连接所有字段名及对应值)
+system参数集合中的did字符串(如果有)+time字串+userid+usertoken+appkey+apptoken，样式如下：

"<attr>:<val>, ...,<attr>:<val>, did:<val>, time:<val>, userid:<val>,usert oken:<val>,appkey:<val>,apptoken:<val>"

2.将"签名原始串"进行MD5编码，并转化为32位的16进制小写字符串，作为sign签名值。

**Note:**

- 智能应用接入到云平台前必须先到云平台进行注册，申请并获取该应用的appkey和apptoken。
- 用户设备如果需要被智能应用管理时，需在该智能应用App上进行授权。智能应用拿到授权token后才能对智能设备进行控制操作。

### 4.2.2 签名范例

请求范例格式如下（JSON）：

```json
{
  "id": 123456,
  "system": {
    "ver": "1.0",
    "lang": "en",
    "userid": "1111111",
    "did": "DID_xxxxxxxx",
    "time": 1445307713,
    "appkey": "APPKEY_xxxxxxxx"
  },
  "method": "TestMethod",
  "params": {
    "param1": "12345",
    "param2": "abcde"
  }
}
```

将 params 部分的param1，param2按升序排序，组成无空格字符串，并在字串前加method，最后拼接did、time、userid、usertoken、appkey、apptoken。最后组成的签名原始串如下：

```
method:TestMethod, param1:12345,param2:abcde, did:DID_xxxxxxxx, time:1445307713,userid:1111111,usertoken:abcdefghijklmnopqrstuvwx, appkey:APPKEY_XXXXXXXX, apptoken:ABCDEFGHIKJLMJOBPOOFPDFDA
```

#### 签名值即对上述签名原始串计算MD5值，即：

```
sign=MD5("method:TestMethod,param1:12345,param2:abcde,did:DID_XXXXXXXX ,time:1445307713,userid:1111111,usertoken:abcdefghijklmnopqrstuvwx,appkey:APPKEY_XXXXXXXX,apptoken:ABCDEFGHIKJLMJOBPOOFPDFDA")
```

#### 最终sign值为：

`2602efca4b1924fb1a7e62b78f2285b2`

**Note:**

接口请求中经常遇到的错误返回`signerror`，一般原因如下：

- 仔细查看文档原始签名串的生成方式，留意params中参数的拼接字符是否正确；
- 用户授权获取usertoken时是否传入了did参数，在接口请求时需要将该字段信息保持一致；
- usertoken无效，即接口传入的usertoken错误或已失效，是否已经进行过令牌刷新操作等；


---

← [上一页: 4.1.4 应答JSON格式](CloudAPI-4.1.4-应答JSON格式) | [下一页: 4.2.1 签名算法](CloudAPI-4.2.1-签名算法)

[📋 返回目录](Home)