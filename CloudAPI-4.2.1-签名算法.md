← [上一页: 4.2 安全策略](CloudAPI-4.2-安全策略) | [下一页: 4.2.2 签名范例](CloudAPI-4.2.2-签名范例)

---

### 4.2.1 签名算法

完成签名算法，需要如下两个步骤：

1.收集签名原始串，"签名原始串"=method+params参数集合字串(将所有字段按升序排列后，依次连接所有字段名及对应值)
+system参数集合中的did字符串(如果有)+time字串+userid+usertoken+appkey+apptoken，样式如下：

"<attr>:<val>, ...,<attr>:<val>, did:<val>, time:<val>, userid:<val>,usert oken:<val>,appkey:<val>,apptoken:<val>"

2.将"签名原始串"进行MD5编码，并转化为32位的16进制小写字符串，作为sign签名值。

**Note:**

- 智能应用接入到云平台前必须先到云平台进行注册，申请并获取该应用的appkey和apptoken。
- 用户设备如果需要被智能应用管理时，需在该智能应用App上进行授权。智能应用拿到授权token后才能对智能设备进行控制操作。


---

← [上一页: 4.2 安全策略](CloudAPI-4.2-安全策略) | [下一页: 4.2.2 签名范例](CloudAPI-4.2.2-签名范例)

[📋 返回目录](Home)