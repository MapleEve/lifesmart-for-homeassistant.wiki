← [上一页: 有安防设备事件消失](DeviceSpec-有安防设备事件消失) | [下一页: 撤防操作](CloudAPI-撤防操作)

---

# 布防操作

elog字段定义：

- cgy="sys",
- cls="arm", lv=0,
- info="0",
- obj="执行操作的LifeSmart用户ID", lc = 防区ID,格式为"\${AGT}/me/lc"或"\${AGT}/me/lc/sub/\${area_id}"

示例：userid="7722454", agt="A3QAAABmAFAGRzczXXXXXX", idx="s", devtype="elog", ts=1675662554000, elog={cgy="sys", cls="
arm", lv=0, info="0", obj="7722454", lc="A3QAAABmAFAGRzczXXXXXX/me/lc"}


---

← [上一页: 有安防设备事件消失](DeviceSpec-有安防设备事件消失) | [下一页: 撤防操作](CloudAPI-撤防操作)

[📋 返回目录](Home)