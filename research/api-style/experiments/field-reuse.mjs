// Rerun of the field-number test without a library: the protobuf binary
// form of a varint field is a tag (number << 3 | 0) then the value.
const varint = (n) => { const b = []; do { b.push((n & 127) | (n > 127 ? 128 : 0)); n >>>= 7; } while (n); return b; };
const encode = (field, value) => [...varint(field << 3), ...varint(value)];
const read = (b) => { let v = 0, s = 0, x; do { x = b.shift(); v |= (x & 127) << s; s += 7; } while (x & 128); return v; };
const decode = (bytes, names) => { const b = [...bytes]; const tag = read(b); return { [names[tag >>> 3]]: read(b) }; };

const bytes = encode(2, 4999); // written as price_cents
console.log(decode(bytes, { 2: 'price_cents' }), '->', decode(bytes, { 2: 'quantity' }));
