# 全球地铁图集

用浏览器打开 index.html 即可离线浏览。2026-12-15 的数据快照包含 323 个轨道网络，合并为 282 个城市和都市圈，含部分轻轨和市郊铁路。出行请以当地运营方公告为准。

## 修改和构建

编辑 source/page.txt 中的 HTML、样式和交互代码，保留 DATA_HERE 占位符。直接修改 index.html 会在下次生成时被覆盖。

从仓库根目录运行以下命令，需要 Python 3.10+ 和 Node.js，无需第三方包。

~~~powershell
cd source
python pack.py
node verify.js
cd ..
~~~

verify.js 模拟城市切换、线路选择、站点定位和缩放。提交前请打开 index.html 检查实际显示。

## 数据更新

来源为 [OSM Subway Validator](https://maps.mail.ru/osm/tools/subways/latest/)。source/names.tmp 是城市清单，source/osm 下的 JSON 是对应的 GeoJSON 数据。更新已有城市可下载同名 .geojson 文件，以 .json 扩展名保存。若清单有变化，请同步检查 build.py 中按城市顺序排列的中文名称及 pack.py 中按国家英文名排序的译名，更新页面日期后重新构建。

确认改动后，在根目录提交并推送。

~~~powershell
git status
git add source index.html README.md
git commit -m "更新地铁图集"
git push
~~~

地图数据 © [OpenStreetMap 贡献者](https://www.openstreetmap.org/copyright)，原始及整理后的地图数据库按 [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/) 提供。
