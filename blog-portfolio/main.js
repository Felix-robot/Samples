const ENROLLMENT_YEAR = 2025; // 入学年份：当前为大一，如实际不同请修改此值

function computeGrade(now){
  // 学年以每年 9 月为界：入学当年全年均为大一；到次年 9 月才升为大二
  const year = now.getFullYear();
  const month = now.getMonth()+1; // 1..12
  const diffYears = year - ENROLLMENT_YEAR;
  let offset;
  if(diffYears <= 0){
    offset = 0; // 入学当年（含同年任意月份）显示大一
  }else{
    offset = month >= 9 ? diffYears : diffYears - 1;
  }
  const labels = ["大一","大二","大三","大四","毕业"];
  const idx = Math.max(0, Math.min(offset, labels.length - 1));
  return labels[idx];
}

function initGrade(){
  const gradeEl = document.getElementById('grade');
  if(gradeEl){
    gradeEl.textContent = computeGrade(new Date());
  }
  const yearEl = document.getElementById('year');
  if(yearEl){
    yearEl.textContent = new Date().getFullYear();
  }
}

document.addEventListener('DOMContentLoaded', initGrade);


