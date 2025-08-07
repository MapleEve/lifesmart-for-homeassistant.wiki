← [上一页: 若失败则返回：](CloudAPI-若失败则返回) | [下一页: ListNodes](ZigBee-ListNodes)

---

### 2.1.3 动作(act)定义

当前支持的act有如下：

| 动作(act)                | 动作参数(actargs)                                       | 描述                          |
|:-----------------------|:----------------------------------------------------|:----------------------------|
| ListNodes              | -                                                   | 列出智慧中心当前ZigBee设备集合          |
| GetNodeInfo            | {me或idx}                                            | 获取ZigBee设备节点信息              |
| SoftReboot             | -                                                   | 软重启智慧中心ZigBee模块             |
| Reset                  | -                                                   | 重置ZigBee模块                  |
| CancelCommand          | -                                                   | 取消正在执行的ZigBee命令             |
| GetNodeRSSI            | {me或idx}                                            | 查看ZigBee设备/网关的信号强度          |
| GetNodeTopology        | {me或idx, Topology_start}                            | 查看ZigBee设备/网关拓扑图            |
| RequestValue           | {me或idx, zcl, endpoint, attributeId}                | 查看ZigBee设备特定zcl下相关属性        |
| RefreshNodeInfo        | {me或idx}                                            | 刷新ZigBee设备所有相关簇的相关属性        |
| ExecuteDoorLockCommand | {me或idx, zcl, endpoint, command, command_data}      | 设置/查询/删除ZigBee门锁密码          |
| UpdateNetworkChannel   | {channel}                                           | 修改ZigBee网络信道                |
| SetValue               | {me或idx, zcl, endpoint, attributeId, attributeData} | 设置ZigBee设备特定zcl下相关属性        |
| SetCommand             | {me或idx, zcl, endpoint, commandData}                | 设置ZigBee设备特定zcl下相关命令        |
| StartOta               | {key}                                               | 升级某一类别的ZigBee设备的固件          |
| UpgradeModuleFW        | {bin, url}                                          | 升级智慧中心ZigBee模块的固件           |
| Native                 | {cmd, proc, ...}                                    | 高级命令，将直接使用动作参数设置命令，为将来扩展使用。 |

说明：关于如何指明具体ZigBee设备，可以使用参数me或idx，两者指明一个即可。  
其me为api.EpGetAll返回的设备的me属性，例如"6df0"，类型为string。  
其idx为api.ZigBeeCtl.ListNodes命令返回数据结构的key属性（需要把字符串类型转换为数字类型，具体见ListNodes描述），例如 1
，类型为number。

其idx也为api.EpGetAll方法返回的Ep数据的zg_nodeid属性。


---

← [上一页: 若失败则返回：](CloudAPI-若失败则返回) | [下一页: ListNodes](ZigBee-ListNodes)

[📋 返回目录](Home)