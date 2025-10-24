

let splitEK=[];

function input(){
    const inp=document.getElementById("vocaInput");
    //console.log(inp.value.split(""));
    let splitLine=inp.value.split("");
    splitEK=[];
    for (let i=0;i<splitLine.length;i++){
        let S=splitEnglish(splitLine[i])
        if (S==undefined){
            continue;
        }
        splitEK.push(S);
    }
    console.log(splitEK);
    inp.value="";
}



function max(a,b){
    if (a>b){
        return a;
    }
    return b;
}

function startTest(){
    let isDone=0;

    for (var id=0;;id+=0){
        let changed=0;
        let past_correct=document.getElementById("correct-"+String(id));
        let past_no=document.getElementById("no-"+String(id));
        let past_jungdap=document.getElementById("jungdap-"+String(id));
        let past_check=document.getElementById("check-"+String(id));
        let past_word_input=document.getElementById("word-"+String(id));
        let past_div=document.getElementById("test-"+String(id));

        changed=max(remove(past_correct), changed);
        changed=max(remove(past_jungdap), changed);
        changed=max(remove(past_check), changed);
        changed=max(remove(past_word_input), changed);
        changed=max(remove(past_div), changed);
        if (changed==0){
            if (isDone==0){
                break;
            }
            isDone=0
            id++;
        }
        else{
            isDone=1;
        }
    }
    // 초기화

    //splitEK=shuffle(splitEK);
    for (let i=0;i<splitEK.length;i++){
        let div = document.createElement("div");
        let word_input = document.createElement("input");
        let check_input = document.createElement("input");
        // 2. 내용 추가
        div.innerText = splitEK[i][0];

        // 3. 스타일 적용
        div.style.color = "black";
        div.style.backgroundColor = "white";
        div.style.padding = "10px";
        div.style.margin = "5px";
        div.id="test-"+String(i);

        word_input.type="text";
        word_input.id="word-"+String(i);

        check_input.type="button";
        check_input.value="확인";
        check_input.id="check-"+String(i);
        check_input.onclick= () => check(i);
        // 4. 화면에 붙이기 (부모 요소 선택 후 append)
        document.body.appendChild(div);
        div.appendChild(word_input);
        div.appendChild(check_input);
    }
}

function shuffle(array) {
    for (let i = array.length - 1; i > 0; i--) {
        const j = Math.floor(Math.random() * (i + 1)); // 0 ~ i 사이 랜덤
        [array[i], array[j]] = [array[j], array[i]];   // swap
    }
    return array;
}

function remove(child){
    if (child) {
        console.log(child);
        child.parentNode.removeChild(child); // 부모에서 div 제거
        return 1;
    }
    return 0;
}

function check(id){
    let testDiv=document.getElementById("test-"+String(id));
    let changed=1;


    while (1){
        changed=0;
        let past_correct=document.getElementById("correct-"+String(id));
        let past_no=document.getElementById("no-"+String(id));
        let past_jungdap=document.getElementById("jungdap-"+String(id));

        if (past_correct) {
            past_correct.parentNode.removeChild(past_correct); // 부모에서 div 제거
            changed=1
        }
        if (past_no) {
            past_no.parentNode.removeChild(past_no); // 부모에서 div 제거
            changed=1
        }
        if (past_jungdap) {
            past_jungdap.parentNode.removeChild(past_jungdap); // 부모에서 div 제거
            changed=1
        }

        if (changed==0){
            break;
        }

    }
    //옛날 거 없애기

    console.log(testDiv);
    let jungdap=document.createElement("div");
    let correct= document.createElement("input");
    let no= document.createElement("input");


    correct.type="button";
    correct.style.backgroundColor="aqua";
    correct.id="correct-"+String(id);
    correct.onclick=()=> checkEnd(id,  "rgb(31, 120, 50)");

    no.type="button"
    no.style.backgroundColor="red";
    no.id="no-"+String(id);
    no.onclick=()=> checkEnd(id, "rgba(144, 65, 65, 1)");

    jungdap.innerText=splitEK[id][1];
    jungdap.id="jungdap-"+String(id);

    testDiv.appendChild(jungdap);
    testDiv.appendChild(correct);
    testDiv.appendChild(no);
}

function checkEnd(id, color){
    let testDiv=document.getElementById("test-"+String(id));

    while (1){
        let changed=0;
        let past_correct=document.getElementById("correct-"+String(id));
        let past_no=document.getElementById("no-"+String(id));
        let past_jungdap=document.getElementById("jungdap-"+String(id));

        if (past_correct) {
            past_correct.parentNode.removeChild(past_correct); // 부모에서 div 제거
            changed=1
        }
        if (past_no) {
            past_no.parentNode.removeChild(past_no); // 부모에서 div 제거
            changed=1
        }
        if (past_jungdap) {
            past_jungdap.parentNode.removeChild(past_jungdap); // 부모에서 div 제거
            changed=1
        }

        if (changed==0){
            break;
        }

    }

    testDiv.style.backgroundColor=color;

}







function splitEnglish(line){
    let words=line.split(" ");
    let index=words.length;
    for (let i=0;i<words.length;i++){
        let C=choose(words[i]);
        if (C==0){
            index=i;
            break;
        }
    }
    if (index!=words.length){
        return [words.slice(0,index).join(" "), words.slice(index,words.length).join(" "),]
    }

}

function choose(word){
    let word_array=word.split("");
    for (i=0;i<word.length;i++){
        if (isKorean(word_array[i])){
            return 0;
        }
        if (isEnglish(word_array[i])){
            return 1;
        }

    }
    return 2;
}

function isKorean(char) {
  const code = char.charCodeAt(0);
  return code >= 0xAC00 && code <= 0xD7A3;
}

function isEnglish(char) {
  const code = char.charCodeAt(0);
  return (code >= 0x41 && code <= 0x5A) || (code >= 0x61 && code <= 0x7A);
}
