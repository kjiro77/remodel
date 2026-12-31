load("script/utils.js");
var RemodelShips = Java.type("logbook.internal.Ship");
var RemodelInfo = Java.type("logbook.dto.ShipInfoDto");
var RemodelInteger = Java.type("java.lang.Integer");

function header() {
    return ["最高改造", "最終Lv", "到達Lv", "残りLv", "改造判定"];
}

function begin(specdiff) {}
function end() {}

function body(ship) {
    var blank = [null, null, null, null, null];
    var lv = ship.lv;
    if (lv === 1) return toComparable(blank);

    // 循環に入った最初の形態で止め、循環内の改造条件は含めない。
    var seen = {};
    var path = [];
    var info = ship.shipInfo;
    while (true) {
        if (!info || info === RemodelInfo.EMPTY || !(info.shipId > 0)) {
            return toComparable(["ID不明", null, null, null, "要確認"]);
        }
        var id = info.shipId;
        if (seen[id] !== undefined) {
            path.length = seen[id];
            break;
        }
        if (!info.aftershipid) {
            if (info.afterlv > 0) return toComparable(["ID不明", null, null, null, "要確認"]);
            break;
        }
        seen[id] = path.length;
        path.push(info.afterlv);
        info = RemodelShips.get(info.aftershipid);
    }
    if (!path.length) return toComparable(blank);

    var last = path[path.length - 1];
    var high = 0;
    for (var i = 0; i < path.length; i++) {
        if (!(path[i] > 0)) {
            return toComparable([info.name, last > 0 ? RemodelInteger.valueOf(last) : null,
                null, null, "要確認"]);
        }
        high = Math.max(high, path[i]);
    }
    return toComparable([info.name, RemodelInteger.valueOf(last), RemodelInteger.valueOf(high),
        RemodelInteger.valueOf(Math.max(0, high - lv)), lv >= high ? "Lv達成・未改造" : "育成中"]);
}
