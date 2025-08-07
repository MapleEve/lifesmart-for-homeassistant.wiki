← [上一页: KeyPad 认证无权限](CloudAPI-KeyPad-认证无权限) | [下一页: KeyPad 管理认证失败](CloudAPI-KeyPad-管理认证失败)

---

# elog字段定义:

- cgy="nty",
- cls = "fail", lv = 2,
- info = "OK:2,ENP:8"，请求的用户ID分别为2和8，其中2成功，8没有权限
- obj = "请求的操作",例如"disarm", lc = "发起认证的设备"

示例：userid="7722454", agt = "A3QAAABmAFAGRzczXXXXXX", idx = "s", devtype = "elog", ts=1675662554000, elog = {cgy = "
nty", cls = "fail", lv = 2, info = "OK:2,ENP:8", obj="disarm", lc = "A3QAAABmAFAGRzczXXXXXX/me/ep/2765"}


---

← [上一页: KeyPad 认证无权限](CloudAPI-KeyPad-认证无权限) | [下一页: KeyPad 管理认证失败](CloudAPI-KeyPad-管理认证失败)

[📋 返回目录](Home)