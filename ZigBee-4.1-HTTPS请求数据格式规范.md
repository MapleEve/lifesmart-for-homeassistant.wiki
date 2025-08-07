← [上一页: 4. 智能应用API](ZigBee-4.-智能应用API) | [下一页: 4.1.2 请求 Body JSON格式](CloudAPI-4.1.2-请求-Body-JSON格式)

---

## 4.1 HTTPS请求数据格式规范

### 4.1.1 URL

请求协议：HTTPS  
请求方法：POST  
请求URL：请务必使用授权接口返回的服务器地址（svrurl字段）作为用户对应的服务地址具体服务地址列表请参考附录2服务代号及地址对应表(
请务必使用授权接口返回的svrrgnid匹配对应的webSocket服务URL)

### 4.1.2 请求 Body JSON格式

| 字段类别   | 字段名    | 描述                                 |
|--------|--------|------------------------------------|
| -      | id     | 消息序列号                              |
| system | ver    | Protocol version                   |
| system | lang   | Language                           |
| system | userid | user id                            |
| system | appkey | appkey                             |
| system | did    | (可选)终端唯一id，如果在授权时填写，则此处必须填入相同id    |
| system | time   | UTC时间戳，自1970年1月1日起计算的时间，单位为秒       |
| system | sign   | 签名值                                |
| -      | method | API request method name            |
| -      | params | 方法使用的参数集合 &lt;attr&gt;:&lt;val&gt; |

请求字段释义如下：

**system 参数说明：**

- **ver：** 版本号现是1.0
- **lang：** 默认值是"en"，支持"en"，"zh"
- **userid：** 授权时获取的userid
- **appkey：** 智能应用注册时获取的appkey
- **did：** 设备终端唯一id。如果需要多终端支持时，则必须填入。如果授权时填写该参数，则此时必须传入该参数，并且值要与授权时候填写的值相同
- **time：** 请求时的时间戳(UTC)，零时区时间
- **sign：** 签名值，服务端用作签名校验。签名算法见：4.2.1

**method：** 目前支持的命令方式如下：

| 方法名称                  | URL后缀信息                   | 描述                                                  |
|-----------------------|---------------------------|-----------------------------------------------------|
| EpAddAgt              | api.EpAddAgt              | 添加智慧设备                                              |
| EpDeleteAgt           | api.EpDeleteAgt           | 删除智慧设备                                              |
| EpGetAllAgts          | api.EpGetAllAgts          | 查询所有的智慧中心                                           |
| EpAdd                 | api.EpAdd                 | 添加子设备                                               |
| EpRemove              | api.EpRemove              | 删除子设备                                               |
| EpSearchSmart         | api.EpSearchSmart         | 获取智慧中心搜索到的附近其它智慧设备                                  |
| EpAddSmart            | api.EpAddSmart            | 把搜索到的附近智慧设备添加到智慧中心                                  |
| EpSearchIDev          | api.EpSearchIDev          | 获取智慧中心搜索到的附近IP网络设备                                  |
| EpAddIDev             | api.EpAddIDev             | 把搜索到的附近IP网络设备添加到智慧中心                                |
| EpGetAll              | api.EpGetAll              | 查询该账户下授权给该App的所有智慧设备信息。若该App没有摄像头权限则返回的设备列表中不包括摄像头。 |
| EpGet                 | api.EpGet                 | 获取单个设备信息                                            |
| EpSet                 | api.EpSet                 | 控制单个设备                                              |
| EpsSet                | api.EpsSet                | 控制多个设备                                              |
| EpCmd                 | api.EpCmd                 | 控制单个设备(高级命令)                                        |
| EpSetVar              | api.EpSetVar              | 控制单个设备 (低级命令)                                       |
| EpBatchSet            | api.EpBatchSet            | 批量快速设置多个设备属性                                        |
| EpGetAttrs            | api.EpGetAttrs            | 获取设备扩展属性                                            |
| EpTestRssi            | api.EpTestRssi            | 测试射频设备信号强度                                          |
| EpUpgradeAgt          | api.EpUpgradeAgt          | 升级智慧中心                                              |
| EpRebootAgt           | api.EpRebootAgt           | 重启智慧中心                                              |
| EpGetAgtLatestVersion | api.EpGetAgtLatestVersion | 获取智慧中心最新版本号                                         |
| EpGetAgtState         | api.EpGetAgtState         | 获取智慧设备状态                                            |
| EpMaintOtaFiles       | api.EpMaintOtaFiles       | 查看或维护智慧中心上的OTA文件列表                                  |
| EpMaintOtaTasks       | api.EpMaintOtaTasks       | 查看或维护智慧中心上的OTA任务列表                                  |
| EpMaintAgtRM          | api.EpMaintAgtRM          | 备份恢复智慧中心的配置，包括子设备以及AI的所有配置数据                        |
| EpConfigAgt           | api.EpConfigAgt           | 设置智慧中心配置，如是否允许本地登录、修改                               |
| SceneGet              | api.SceneGet              | 获取场景                                                |
| SceneSet              | api.SceneSet              | 触发场景                                                |
| RegisterUser          | auth.RegisterUser         | 注册新用户                                               |
| UnregisterUser        | auth.UnregisterUser       | 移除用户的授权，注意：该接口不会删除用户，只会回收授权。                        |

**params：** 命令使用的参数

- **ATTR_NAME：** 属性名称，详见《智慧设备属性定义》
- **ATTR_VALUE：** 属性值，详见《智慧设备属性定义》

### 4.1.4 应答JSON格式

| 应答字段    | 描述                              |
|---------|---------------------------------|
| id      | 消息id号，与请求的消息id号相同               |
| code    | 成功：0；错误：详见4.3错误码                |
| message | 如果code等于0即成功，则返回结果信息；否则返回错误文本信息 |

### 4.1.1 URL

请求协议：HTTPS  
请求方法：POST  
请求URL：请务必使用授权接口返回的服务器地址（svrurl字段）作为用户对应的服务地址具体服务地址列表请参考附录2服务代号及地址对应表(
请务必使用授权接口返回的svrrgnid匹配对应的webSocket服务URL)


---

← [上一页: 4. 智能应用API](ZigBee-4.-智能应用API) | [下一页: 4.1.2 请求 Body JSON格式](CloudAPI-4.1.2-请求-Body-JSON格式)

[📋 返回目录](Home)