← [上一页: 撤防状态下,有安防设备事件产生](DeviceSpec-撤防状态下有安防设备事件产生) | [下一页: 布防操作](CloudAPI-布防操作)

---

# 有安防设备事件消失

elog字段定义:

- cgy="msg",
- cls=触发事件的设备IO属性,例如"TR","A","M", lv=1,
- info="0",
- obj = 设备ID,格式为"\${AGT}/me/ep/\${ME_ID}", lc = 防区ID,格式为"\${AGT}/me/lc"或"\${AGT}/me/lc/sub/\${area_id}"
  ,没有防区则为""

示例：userid="7722454", agt="A3QAAABmAFAGRzczXXXXXX", idx="s", devtype="elog", ts=1675662554000, elog={cgy="msg", cls="
TR", lv=1, info="0", obj="A3QAAABmAFAGRzczXXXXXX/me/ep/2722", lc="A3QAAABmAFAGRzczXXXXXX/me/lc"}


---

← [上一页: 撤防状态下,有安防设备事件产生](DeviceSpec-撤防状态下有安防设备事件产生) | [下一页: 布防操作](CloudAPI-布防操作)

[📋 返回目录](Home)