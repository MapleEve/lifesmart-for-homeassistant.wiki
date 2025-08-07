← [上一页: 4.2.1 签名算法](CloudAPI-4.2.1-签名算法) | [下一页: 4.3 错误码](CloudAPI-4.3-错误码)

---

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

← [上一页: 4.2.1 签名算法](CloudAPI-4.2.1-签名算法) | [下一页: 4.3 错误码](CloudAPI-4.3-错误码)

[📋 返回目录](Home)