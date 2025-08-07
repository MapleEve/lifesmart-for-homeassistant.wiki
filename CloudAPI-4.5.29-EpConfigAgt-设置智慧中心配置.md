← [上一页: 4.5.28 EpMaintCartFiles 查看或维护智慧中心上的Cart文件列表](CloudAPI-4.5.28-EpMaintCartFiles-查看或维护智慧中心上的Cart文件列表) | [下一页: 4.5.30 NatureCtl 设置Nature面板首页按键等配置](CloudAPI-4.5.30-NatureCtl-设置Nature面板首页按键等配置)

---

### 4.5.29 EpConfigAgt 设置智慧中心配置

#### 4.5.29.1 JSON请求数据格式

| 类型                  | 定义               | 必须 | 描述                                   |
|:--------------------|:-----------------|:---|:-------------------------------------|
| Interface Name      | EpConfigAgt      |    | 设置智慧中心的配置，包括是否允许本地登录、修改本地登录密码等。      |
| Partial URL         | api.EpConfigAgt  | Y  |                                      |
| Content Type        | application/json | Y  |                                      |
| HTTP Method         | POST             | Y  |                                      |
| **Request Content** | **system**       |    |                                      |
|                     | &emsp;`ver`      | Y  | 1.0                                  |
|                     | &emsp;`lang`     | Y  | en                                   |
|                     | &emsp;`sign`     | Y  | 签名值                                  |
|                     | &emsp;`userid`   | Y  | User ID                              |
|                     | &emsp;`appkey`   | Y  | appkey                               |
|                     | &emsp;`did`      | O  | (可选)终端唯一id。如果在授权时填入了，此处必须填入相同id      |
|                     | &emsp;`time`     | Y  | UTC时间戳，自1970年1月1日起计算的时间，单位为秒         |
|                     | **method**       | Y  | EpConfigAgt                          |
|                     | **params**       |    |                                      |
|                     | &emsp;`agt`      | Y  | 智慧中心ID                               |
|                     | &emsp;`act`      | Y  | 操作指令，类型为字符串，具体参考4.5.29.2说明           |
|                     | &emsp;`actargs`  | O  | 操作指令参数，为JSON对象的序列化字符串，具体参考4.5.29.2说明 |
|                     | **id**           | Y  | 消息id号                                |

#### 4.5.29.2 act与actargs参数列表

| Function 功能 | act 操作指令字符串          | actargs 操作指令参数                                                                                                                                                                                      | Response 返回结果                                                                                                                               |
|:------------|:---------------------|:----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|:--------------------------------------------------------------------------------------------------------------------------------------------|
| 查询是否允许本地登录  | queryLocalPermission | 不需要提供参数，可以为null或空对象                                                                                                                                                                                 | {stat, policy}，stat指示特定的状态，当stat为"locked"即表明禁止本地登录，stat为"normal"则表示允许本地登录；policy指示本地账号策略，当值为"[nolsi]"表明本地互联必须提供正确的账号/密码，否则不允许登录。缺省为""，表示允许。 |
| 设置本地登录权限    | setLocalPermission   | {stat，policy}，stat指明是否允许本地登录，当stat为"locked"即表明禁止本地登录，stat为"normal"则表示允许本地登录；policy指明本地账户策略，当值为"[nolsi]"表明本地互联必须提供正确的账号/密码，否则不允许登录。缺省为""，表示允许。                                                       | "success"                                                                                                                                   |
| 设置本地登录密码    | setLocalPwd          | {pwd}，pwd指明本地登录admin账号所使用的密码，本地登录admin账号缺省密码为admin，可以修改为需要的密码。注意：pwd需要使用标准Base64编码，例如假定密码设置为"123456"，则pwd="MTIzNDU2"。密码有长度要求，密码是不可逆的加密方式存储在智慧中心上，设置的密码不允许查询，密码是不可逆的加密方式存储在智慧中心上，因此没有queryLocalPwd动作 | "success"                                                                                                                                   |
| 查询智慧中心时区    | queryTimezone        | {}，不需要提供参数，可以为null或空对象                                                                                                                                                                              | {tmzone}，tmzone指明当前所设置的时区                                                                                                                   |

| Function 功能      | act 操作指令字符串 | actargs 操作指令参数                                                                                                                                                                          | Response 返回结果                                                                                  |
|:-----------------|:------------|:----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|:-----------------------------------------------------------------------------------------------|
| 设置智慧中心时区         | setTimezone | {tmzone}，tmzone指明需要设置的时区，例如tmzone=8表示东八区                                                                                                                                                | "success"                                                                                      |
| 查询智慧中心地理位置       | queryLoc    | {}，不需要提供参数，可以为null或空对象；                                                                                                                                                                 | {lnglat}，lnglat返回当前设置的地址位置，其格式为"lng，lat"的字符串                                                   |
| 设置智慧中心地理位置       | setLoc      | {lnglat,fullsync}，lnglat指明需要设置的地理位置，类型为字符串，格式为"lng，lat"，例如"120.15507，30.274084"为杭州市经纬度；fullSync=1表示全量同步，因为Loc实际上除了存储lnglat之外还可以存储其它地理位置信息，如果fullSync=1则不包含在参数里面的其它键值都会被删除，缺省fullSync=0; | "success"                                                                                      |
| 查询智慧中心系统Mac、Ip信息 | querySys    | {}，不需要提供参数，可以为null或空对象；                                                                                                                                                                 | 返回系统信息，说明智慧中心当前的IP地址                                                                           |
| 查询智慧中心扩展服务       | queryExSvc  | {verbose=1/0}，查询扩展服务，verbose=1表示返回详细的信息，仅显示配置并处于使能状态，缺省verbose=0;                                                                                                                       | 返回扩展服务当前的配置以及状态。例如天气预报扩展服务配置：{"enable": true, "appkey": "XXX", "apptoken": "YYY", "url":"YYY"} |
| 配置智慧中心扩展服务       | setExSvc    | {svcId, args={}, reload=1/0} 配置扩展服务。svcId指明扩展服务Id，args指明扩展服务配置参数，reload=1表示配置变更后需要重新加载立即生效。具体参考4.5.28.4说明                                                                               | "success"                                                                                      |

| Function 功能  | act 操作指令字符串 | actargs 操作指令参数                                                                                                                                                                      | Response 返回结果                                                                                                                                                  |
|:-------------|:------------|:------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|:---------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 操作智慧中心扩展服务   | operExSv    | {svId,act,actargs={}}操作扩展服务。svcId指明扩展服务Id，act指明操作的指令，值类型为字符串，actargs指明操作指令的参数，值类型为对象。具体参考4.5.28.4说明                                                                                 | "success"                                                                                                                                                      |
| 查询智慧中心网络信息   | netInfo     | {}，不需要提供参数，可以为null或空对象；                                                                                                                                                             | 返回网络信息，例如：{"gateway":["? (192.168.4.1) at 24:fb:65:60:e3:03 [ether] on eth0\n"]} gateway是一个数组，里面的条目是ARP协议返回的网关信息，可基于ARP协议自行解析网关MAC地址。                          |
| 查询智慧中心网络模块配置 | queryNifCfg | {ifn,verbose=1/0}，查询网络模块配置，verbose=1表示返回详细的信息，缺省verbose=0。当前ifn值如下可选：<br/>- "eth0"：网卡<br/>- "eth1"：华为4G Wifi USB-dongle<br/>- "ppp0"：2G模块<br/>- "wlan0"：Wi-Fi<br/>- "usbeth0"：USB网卡 | {${ifn}:{....}} 返回查询的ifn当前的配置，例如：{"wlan0":{"enable": true,"metric": 100,"C_NetworkType":"","mode":"","C_WPAPSK": "12345678","C_HWMode": "PEN","name":"wlan0"}} |

| Function 功能   | act 操作指令字符串  | actargs 操作指令参数                                                                                                                                                                                                    | Response 返回结果                                                                                                           |
|:--------------|:-------------|:------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|:------------------------------------------------------------------------------------------------------------------------|
| 设置智慧中心网络模块    | setNifCfg    | {ifn,enable=true/false} 使能/去使能网络模块。当前ifn值如下可选：<br/>- "eth0"：网卡<br/>- "eth1"：华为4G wifi USB-dongle<br/>- "ppp0"：2G模块<br/>- "wlan0"：Wi-Fi<br/>- "usbeth0"：USB网卡<br/>- "wwan0"：WWAN-4G模块 4G-CAT4<br/>- "usb0"：4G-CAT1 | "success"                                                                                                               |
| 查询智慧中心本地互联白名单 | queryLsiWhit | {}，不需要提供参数，可以为null或空对象。有关智慧中心本地互联白名单说明请参考4.5.28.5说明                                                                                                                                                               | 返回当前设置的白名单列表 [{lsid,user,pwd,addr},...] <br/>- lsid为智慧设备的LSID（一般等同于智慧设备的agt属性）<br/>- user为智慧设备的登录账号<br/>- pwd为智慧设备的登录密码 |

| Function 功能    | act 操作指令字符串     | actargs 操作指令参数                                                                                                                                                                                                                                                                                                     | Response 返回结果                                                                              |
|:---------------|:----------------|:-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|:-------------------------------------------------------------------------------------------|
| 设置智慧中心本地互联白名单  | setLsiWhitelist | [["-","lsid"], ["+", lsid,user, pwd]] 设置白名单，支持多条目一起设置。每个条目为一个JSONArray，<br/>- 条目第一项为"+"或者"-"，"+"指示添加白名单，"-"指示删除白名单；<br/>- 条目第二项为智慧设备的lsid，若为删除白名单操作，则第二项值为要删除的lsid；<br/>- 条目第三项为智慧设备的登录账号，只有添加白名单的时候才需要填写；<br/>- 条目第四项为智慧设备的登录密码，只有添加白名单的时候才需要填写；<br/>提示：Update修改操作与添加操作参数一样，如果已经存在该lsid的白名单，则会覆盖该lsid的user、pwd设置。 | [{ret, retMsg}, ...] 返回设置列表项每一项设置是否成功，ret不等于0，并且retMsg指示具体的错误信息                            |
| 查询智慧中心本地互联搜索策略 | queryLsiPolicy  | {}，不需要提供参数，可以为null或空对象；                                                                                                                                                                                                                                                                                            | {policy}，policy指示当前的本地互联策略，其值可为"whitelist"或""。当为"whitelist"时候只给白名单设备发送搜索包，否则智慧中心会发送组播/广播包。 |
| 设置智慧中心本地互联搜索策略 | setLsiPolicy    | {policy: "whitelist" or ""}                                                                                                                                                                                                                                                                                        | "success"                                                                                  |
| 复位无线射频模块       | resetRfModule   | {}，不需要提供参数，可以为null或空对象；                                                                                                                                                                                                                                                                                            | "success"                                                                                  |

#### 4.5.29.3 范例 - setLocalPermission

- 我们假定：

appkey为APPKEY_XXXXXXXX，实际需要填写真实数据；  
apptoken为APPTOKEN_XXXXXXXX，实际需要填写真实数据；  
usertoken为USERTOKEN_XXXXXXXX，实际需要填写真实数据；  
sign为SIGN_XXXXXXXX，实际需要填写真实签名数据；  
agt为AGT_XXXXXXXX，实际需要填写真实数据；

请求地址：svrurl+PartialURL，例如：

`https://api.ilifesmart.com/app/api.EpConfigAgt`

##### 请求信息：

```json
{
  "id": 974,
  "method": "EpConfigAgt",
  "system": {
    "ver": "1.0",
    "lang": "en",
    "userid": "1111111",
    "appkey": "APPKEY_xxxxxxxx",
    "time": 1447639497,
    "sign": "SIGN_xxxxxxxx"
  },
  "params": {
    "agt": "AGT_xxxxxxxx",
    "act": "setLocalPermission",
    "actargs": "{\"stat\": \"locked\"}"
  }
}
```

##### 签名原始字符串：

```
method:EpConfigAgt,act:setLocalPermission,actargs:{"stat": "locked"}, agt:AGT_xxxxxxxx, time:1447639497, userid:1111111, usertoken:UsERToKEN_xxxxxxxx,appkey:APPKEY_xxxxxxxx,apptoken:APPTOKEN_xxxxxxxx
```

##### 回复信息：

```json
{
  "id": 974,
  "code": 0,
  "message": "success"
}
```

**说明：**

本地登录，指的是使用LifeSmartApp，在局域网内搜索到智慧中心，然后本地登录该智慧中心，从而进行操作控制。

#### 4.5.29.4 智慧中心ExSv扩展服务说明

##### 天气服务

```json
{
  "svId": "weather",
  "args": {
    "enable": true,
    "svt": "style1",
    "url": "{WEATHER_SERVICE_URL}",
    "appkey": "{APPKEY}",
    "apptoken": "{APPTOKEN}"
  },
  "reload": 1
}
```

说明：

- enable：true/false 是否使能服务
- svt：服务类型，当前填写"style1"即可
- url：天气服务URL
- appkey：天气服务分配的AppKey
- apptoken：天气服务分配的AppToken
- reload：1/0 是否重新加载立即生效

##### MDNS搜索服务

```json
{
  "svId": "lc_mdns",
  "args": {
    "enable": true
  },
  "reload": 1
}
```

说明：

- enable：true/false 是否使能服务
- reload：1/0 是否重新加载立即生效

动作定义－添加MAC地址：

```json
{
  "act": "Addone",
  "actargs": {
    "mac": "70886B14673D"
  }
}
```

#### 4.5.29.5 智慧中心本地互联白名单说明

本地互联指的是LifeSmart智慧设备在局域网内的互相通信功能，例如LifeSmart智慧中心可以在局域网内搜索到LifeSmart摄像头，认证通过之后便可在局域网内播放摄像头的实时视频流、设置摄像头的播放参数、控制摄像头的播放行为等；再比如LifeSmart智慧中心具备级联的功能，可以把下级智慧中心下面的子设备、例如NatureMini下面的子设备同步到本智慧中心下面做为子设备，从而查询/控制natureMini下面的子设备。

一般家庭络智慧设备比较少，可以不用设置本地互联白名单。但如果络环境复杂，智慧设备较多，为了使智慧设备相互隔离、减少网络数据广播风暴、确保安全稳定的使用体检则可以使用本地互联白名单功能。一种典型的应用环境为公租屋、民宿酒店，各个房间的智慧设备都处在一个局域网内，相互都可以被搜索到。而这往往会带来如下问题：

- 现场施工的时候智慧中心搜索局域网内其它智慧设备会搜索到非相关的设备；
- 使用没有隔离，通过局域网可以控制/使用非管理域内的智慧设备；
- 网络拥塞，智慧中心搜索发起的广播包会在局域网内蔓延；

使用本地互联白名单可以解决如上问题。为方便阐述问题，假定有一个房间，里面有如下LifeSmart智慧设备：智慧中心 Agtl、超能面板
NatureMinil、摄像头Cameral。假定Agtl的agt属性为"Agtl_agt";假定NatureMinil的lsid/agt属性为"NatureMinil_agt"
;假定cameral的lsid/agt属性为"Cameral_agt";

##### 调用setLocalPermission指令设置超能面板与摄像头本地访问策略

```json
{
  "agt": "NatureMinil_agt",
  "act": "setLocalPermission",
  "actargs": "{\"policy\":\"[nolsi]\"}"
}
```

```json
{
  "agt": "cameral_agt",
  "act": "setLocalPermission",
  "actargs": "{\"policy\":\"[nolsi]\"}"
}
```

##### 调用setLocalPwd指令设置超能面板与摄像头本地访问密码"123456"

```json
{
  "agt": "NatureMinil_agt",
  "act": "setLocalPwd",
  "actargs": "{\"pwd\":\"MTIzNDU2\"}"
}
```

```json
{
  "agt": "cameral_agt",
  "act": "setLocalPwd",
  "actargs": "{\"pwd\":\"MTIzNDU2\"}"
}
```

##### 调用setLsiWhitelist指令设置相关的智慧设备白名单

```json
{
  "agt": "Agt1_agt",
  "act": "setLsiWhitelist",
  "actargs": "[[\"+ \",\"NatureMini1_agt\",\"admin\",\"123456\"],[\"+ \",\"camera1_agt\",\"admin\",\"123456\"]]"
}
```

##### 调用setLsiPolicy指令设置策略为"whitelist"

只给白名单设备下发检索包：

```json
{
  "agt": "Agt1_agt",
  "act": "setLsiPolicy",
  "actargs": "{\"policy\": \"whitelist\"}"
}
```


---

← [上一页: 4.5.28 EpMaintCartFiles 查看或维护智慧中心上的Cart文件列表](CloudAPI-4.5.28-EpMaintCartFiles-查看或维护智慧中心上的Cart文件列表) | [下一页: 4.5.30 NatureCtl 设置Nature面板首页按键等配置](CloudAPI-4.5.30-NatureCtl-设置Nature面板首页按键等配置)

[📋 返回目录](Home)