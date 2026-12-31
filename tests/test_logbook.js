// Nashorn: load ship_remodel_final.js first, then this file in the same shell.
var masters = {};
function fixture(id, next, level) {
    var info = new RemodelInfo();
    info.setShipId(id);
    info.setName("艦" + id);
    info.setAftershipid(next);
    info.setAfterlv(level);
    masters[id] = info;
}
RemodelShips = {get: function(id) { return masters[id] || RemodelInfo.EMPTY; }};
fixture(1, 2, 80);
fixture(2, 3, 60);
fixture(3, 4, 95);
fixture(4, 3, 95);
fixture(5, 0, 0);
fixture(6, 2, 0);
fixture(7, 99, 30);
fixture(8, 5, 35);
fixture(9, 5, 0);
fixture(10, 0, 20);

var checks = 0;
function expectRow(id, lv, expected) {
    var row = body({shipInfo: masters[id], lv: lv});
    if (row.length !== 5 || header().length !== 5) throw Error("Column count");
    for (var i = 0; i < row.length; i++) {
        if (row[i] !== expected[i]) throw Error([id, lv, i, row[i], expected[i]].join(" / "));
    }
    checks++;
}
begin(false);
var emptyRow = [null, null, null, null, null];
expectRow(1, 1, emptyRow);
expectRow(1, 10, ["艦3", 60, 80, 70, "育成中"]);
expectRow(1, 81, ["艦3", 60, 80, 0, "Lv達成・未改造"]);
expectRow(3, 90, emptyRow);
expectRow(4, 95, emptyRow);
expectRow(5, 20, emptyRow);
expectRow(6, 30, ["艦3", 60, null, null, "要確認"]);
expectRow(7, 30, ["ID不明", null, null, null, "要確認"]);
expectRow(8, 35, ["艦5", 35, 35, 0, "Lv達成・未改造"]);
expectRow(9, 50, ["艦5", null, null, null, "要確認"]);
expectRow(10, 50, ["ID不明", null, null, null, "要確認"]);
end();
print("Logbook OK: " + checks);
