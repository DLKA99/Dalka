import streamlit as st

st.title("🎈 현서의 첫번째 앱")
st.write(
    "안녕하세용 저는 1-8반 현서에용"
)
st.success("집에가고싶어요")
st.info("집에보내주세요")
st.image("data:image/jpeg;base64,/9j/4AAQSkZJRgABAQAAAQABAAD/2wCEAAkGBxITEhUSExIWFRUXFxgXGBcYGBYVGhsXGBUbGhYYFhgYHikgGB0lHxcXITEhJikrLi4uHR8zODMtNygtLisBCgoKDg0OGxAQGi0fICUwKy8tLSstLS0tLS0tKystLS0tLS0tNy0tLS0uLS0tLS0tKy0tLS0tLS0tKy0tLS0tLf/AABEIANwA5QMBIgACEQEDEQH/xAAcAAEAAwADAQEAAAAAAAAAAAAABQYHAQMEAgj/xABIEAABAwICBgYFCAkCBgMAAAABAAIDBBEFEgYTITFBUQcUImFxgTJCkaGxIzNDUmJykrIVJFNjc4KiwdFEgxY0VJPC4Qg1ZP/EABkBAQADAQEAAAAAAAAAAAAAAAABAgQDBf/EACMRAQEAAgEDBAMBAAAAAAAAAAABAhEDEiExIjJBUQQTcRT/2gAMAwEAAhEDEQA/ANwREQEREBERAREQEREBERAREQEREBERAREQEREBERAREQEREBERAREQEREBERARFnOnNbNVVXUKed8DYo9bNJGS12sd8zHccPWI8FFsk3UybaMirHR5jr6qkBl+fic6GYfvGGxP8wsfNWdSgREQEREBERAREQF01lWyJjpJHBjGguc4mwAG8ldyz3pGqRU1FPhrdrbioqeQiYewx33ncOIBUW6m0ybW7ANIKesY58D8wabOBa5jgSLi7XAEXBBHMFSizKkqeqYrC/dDWN1D+QmYLwnzGZvsWmhRhl1TZlNXQiIrIEREBERAREQEREBERAREQebEq1kMUkzzZsbXPce5ouVm2h0LjE6plFpap5nffeA75tvk0AKb6Vqkmnio2ntVczYj/DHbl/pbbzXzHLGHaprm5mtByXFw3cCRwGxZvycu2nXinfbxaLy9XxaWLdHWRCVv8aLsv8y0tPktGWVaYuMTYK1vpUszJD/Dccko/C6/ktShkDmhzTcEAg9xFwr8GW8FeSayfaIi7KCIiAiIgIiIOupnaxjnuNmtBcTyAFysiwfFomtlxKpdk65MMhIOyMdmFvcLDN5q29KdY7qzKON1pKuQQi28R75XeTQfaqVpThsc09HQW+TaySRw5NazVs97vcuPL31h9umE+U1pjQGakfk+cZaaM/bjOdtvG1vNX3RzFG1VLDUN3Sxtd5kbR5G6zzQitc+nMMvztO4wPvxy+i7zbYqZ6KptW2qoT/pp3Fl/2UvyjLdwJcPJU4Lq3Cp5J4q+IiLS5CIiAiIgIiICIiAiIgIiIM4x+bXYyGb20lPf/cnd8Q1vvVJnqzFistYXHVtmjpJOQa+IEO8n29qtWjT9bPX1X7Sqc0H7MIEY94Kh9H8PbV0tZm9GoqJiD4HKxw8MoKz+7kv8dsZ6YuGIUjZYnxO2te1zT4OFl7ei3EXS0EbHn5SAup5OeaI5QT4ixVc0MxJ01MGyfPQuMMo452bL+YsfNenROqbS4nVQucGx1Eball9g1jOxL7spVOC9OVxpyTc20hFFOx2E+gc/hb4ryy428+iAPeu2XNhj8ucwtT6Ko12IVDmERy6tx3Oyh1u/LsuqzLo1JIbz4hWS92t1TfwxgbFX/Rgt+utQkna3e5o8SAuk4lBu10f42/5WZDQagPpROkPOSWV/xcuwaFYd/wBHF7D/AJUf6cT9VafFO13oua7wIPwXYVlB0HoRtZG+I84pZI/yuXxWQ11FE+aDE5ckbS4x1DWztsBe2bY73qcfyMKXjse6rn61i00m+OjYIGcta/tSnyGUe1R2EnW4jVzcImx07fEDO+3mQu/RoinoBUTGzntdUzOP1pO274gBdeg0DhS614IfO987gd/yjrtB8G2UYerkt+nTGakj4o/kcVkbubUwB/8AuRHK4+Ja4exSmEyajGYzubVU7oz3yQuDm+eUu9iitJuxV4fN++dEfCVh/u0L1aWyGJ9HUj6GriufsyXjd+YKMvTyy/ZlO1aoiItLOIiICIiAiIgIiICIiAvPiFQI4pJDuYxzvwtJXoVc6Ragx4ZWOG/UPA8SLf3QUDBarq+D692/VSTH70hc74uCktE6LU0cEZ3iNpP3jtPvK6q+aCmw9jJ2F8erji1YGYvcWgBoHMlRehWHVUb3ucHRUpHycEj9a9p55vVHdcrNw3dtaZ2seqH9XxWw2Mq4if8Aeh3+ZafcunpFwyN/VppASyOZrJACW3jlIabkbbXyru00GQ0c/GOqjHlJdjviFP41QiaCWL67CB472n2gKnN6c5kWeY+MKwSmpgRBC2O+/KN9t1+a9666a+Rub0sov422rsWa2291hEXKgcIiICrGnri+KGkb6VTMyM/cac8n9LVZ1BVdC+TEYJC06uGGQg8NY9wb7coPtV8PO0Xw6dJcZjiLaTqz6jWRuLo2AG0Qs0kg79+5RGg1fKJJKbVz9XaM0T5mOY5gv804n0rcCpYsvirjypW285Tf4KfWzhxkx39kltVrpA2UrZBvjngePKUX9xXs08hz4fUW3tZnHiwhwPuXm6Qf/r6juaD5h4spysiz072kelERbxYqc/a40vmrrhVRrIIpN+eNjva0FepVro1qNZhdG479SwH+UW/srKtTKIiICIiAiIgIiICIiAs66acfijozR5rzVBa1rBwbnbdzuQ4Kw6eaXRYbTGZ9i93ZiZf0n/2A3krGnOdPSirl7ctRV07XTE7XWmHZjb6kYtYC9yq5ZaTJtbdOriOkH/64AfaVY1XukAfIwu+rV059slv7qxNbdcOHKTDdao6KuiZKA2RocA5r7H6zTdp8iF7FwAiz8vJ10Fyq1V6d0EcmqMxc4GxyMc8C2+5aLLjH9I5GhjKKF1RK8Xu1j3tY0jYXWttPAEhVmGVutI3FlUVU1FWTaOKJo4GWQ3/CwH4qoU+PYm2UMkLRMRmFNNDqDI0bxDKHEZrcCr3o9Q4ViUZkFM3WNOWVkmbWxv4h22/gV2w4Lvurc58ImU4oNobSP7rys9+1dDdLDE4Mrad9NfYJLiSEn749HzAU7WdHLG3dR1VRTP3gZzNH4Fkl9ngVCfpGWKTqWJxMa5+yOUbYJhy2+i77JU58Vk8b/iJntY2PBAIIIO0EbQR3FfSpcsb8KfnZmfQOPbZtcacn12HjHfeOCuMUgcA5pBBAII3EHcQs+WOu88LyuDC3NmsM1rX4232uuTGvpcq2PJlj4qyr9IDCaNzALmSSFn4pWhWSTY09zT7gvpzQd4vx819KeTk69IOh6bNhNMeWceFpHbFc1i3RNi76SQQyuvT1cswjJ3MqGSOBZ3B7Rcd4W0r0JdxloiIpQIiICIiAiIgLyYtiMdPC+eVwbHG0uce4cu9etVXG8KfXVUccgIpKdwkeD9NNvY3vYzYTzJHJBmWlOGzVmqq6u7ZqyQQ0dOfoKf0nyuH18gv4kKZ0tpWRw0cLBlY2qp2tA5NP/pSmKS9YxiTiyjgbG3ulm7T/ADDQ0ea8GmnpUQ51kfua4rLy5bzkdcJ6drHLG1ws4Ai4NiL7Qbgr6XKLI7OFSekLSTKw0VO/9YkBzW3Rx2Je5x4GwKm8exKXOykpQHVU18t/RjYPSlk5AcOZVJ0pwKOnnmgYS+RsEUT5TtdJPWS2e4/yjYOAXfh4t+qqZ5a7LP0ZdHFLJRxVVZEJpJWhzWuvkZH6gDRxI23PNahhuHRQRiKFuRjdzRfYOW1fdDTNjjZG0WaxrWgdzQAPgu9bXFC6W6OR11O6F/ZcO1HIPSjkG1r2nxWWRVFQxzqtjctfRu1dXGN08Q2k243b2mlbas703pur4hTVYFmVINLNyLrF0Lj37C3zVM5dbnmJi9YViEdRDHPEbskaHNPcQurHMHhq4XQTsD2OG7iDwc08COBVS6LpTF1ugO6nmzR/wpu20eAOYK+K8u5tDKYmy0U36OrDrYZARTTu9dttsMvDOB7V06OPNJUOw55JjIMlK4/Uv24iebb7O5aNpRgMVbTvp5Nlxdrx6THj0XtPAgrLKsTT00jH7MQw+S9x6xZtDh9mRgWbl45O/wAV0xyXpcKvsx2oMEdW2jdNTPYH6yFwe5ot2s0Rs7YbjZfcpXC8SiqIxLC8PYePEHiCN4I5LNlhlj5jpLL4etcrhFRKv6S4DrKR0NO1rHB2tj4WkDi/MD6rs226uWgWkHXaOOZ2yUXjlb9WVmx4Px81GqI0Zj6ri7mNNoqyJzy3gJ4iLkd5afctX4/J36a5cmPy0tERbHEREQEREBERAXDjbauVHaRVOrpaiT6kMjvYwlBnmhr9Y2oqjvqKmaQH7LXZGe5il6yibIYy76N4kb94AgfFR2hUGSgpW/uWE+LhmPvKml5ud9drTjOwvLiuIMp4ZJ5DZsbS4+W4DvO5epQOMwdZrKKi3sc81Eo5xw7Wg9xeW+xRhj1ZSJt1Np7o6wJ8cbquoH61U2e+/wBGy3ycLeQA2nvJVEq267FXjfrMViZ5U8Gf4hbWsWwoH9NNYRuxOqd7aW7fivQs7SODaURFZAqh0r0ufDZnj0oSydvcYnh3wureo3SWASUlQw7nQyD+goKTovUD9L3G6ooWv845Bb3PWkLIujWfXVtI/eWYb2j3ue0W/pK11U4/bE3yLPdPKcUtbTVzdjJiKWo5drbC8+Bu3zWhKvdIGGdYw+pj9bVl7O58fbYR5tVspuaPCE6MJdW6toTuhn1jB+7nGcW7s2YLw6TYe3D66OpjGWnq3iKZg2NbMfm5QNwzbj5Lo0Ar9ZiLJR/qcPjefvRv2/nV101wcVdFPB6xYXMPESN7TCO+4CrJ1YapvV7IxcKL0YxPrFNFKfTLBnHEOGxwPmCpRedZq6aBQmJm2I4WRv18g8jA66m1DVDM+K4azi0zy+TYsvxcunD74rn7a01EReizCIiAiIgIiICgNPwThtaBe/VprW/hlT68+I0olikiO57HMPg5pH90FFwEg0sBG7Ux/kC9dRO1jXPebNaC5xPAAXJUFoLKeqNhd85TudTvHJ0Ti0e0WKm6unEjHxu3PaWnwcLFeZnNZWNU8IXRmp+Vq4DvZNrGnnHK0OafC9x5KR0Qi1mK1cpGyGGGFvcXkyP/APFV7RfBqhj4ZpOy9jH00oP0jGO+RlHM2+KvmhlAWdZlIsZpy7xa1jWN/KVo4pP2dlMvasaxLS5z6PSCJ7GBxmkZLGCcjXPdC6FzS7bbaG7e9aFprpRU0JbIygfUwZbyPjd2mG+7JYm1tt1kPSP0gUdeynmhZLHU08gc3O0WLbgkZgeBa0rU42tWy48/behg+zaWY+3YFasObKI2CZzHS27bmAtaT9kEkgeajNG9KqSsja6GeN7y1pcwOGZpIuQWnapxSkXmxT5mX+G/8pXpUXpVUauiqX3tlhkN/wCQqBmP/wAf4c4nn4NjhgB+6C91vxBaVj9FWSW6rVMgsNofCJQTzvmFlB9D+DGmwuBrhZ8l5XXFj2/RB/lsrogrGDvxZkrWVLaaaI75oi6J47zG64PkVY6ht2OB4tI9oURiul1BTnLNVRNd9XMHO/C25UVN0l4Vq3O64zZmGWzs1wPq2upFJ6Kbmtpxwio52+XWbN/KtlJWSdBcWsfUVIvlEccIJBHaLnyyb+97Vq9XCHscw7nNLT4EWKieBjeC4pHHWTujIbST1E+RxNheNjS5zSdzc2sU8zTCgLsgq4b7vSFvbuXbpNoTStNPLPbqdK1x1DWk6yRxAjYGjeDutvJK9lSXCK9ThELaO3aY0tkmjZ9Z0TWWNuIa4kd64Xh6+97L9euz1NcCLg3HNR2jUWuxiSS3ZpqYR3+3M7MR+Fo9qjKan/R9THTsfrKGpbmpXk5tW62YxZjvaRtatEwDDWQscWizpXax54lxAA9gACpxcdx5NVOeW8UoigtJdJ4qN9MyQE9YmELSLdkkek6/C9h5qdWtxEREBERAREQF4sKxSGpYZIXh7Q5zCR9Zhs4be9et52HwWNdG2kxw+KXrkcgpppZJoZmsdIwXeWvbIWjsbRe5QX2s0ZbHPNVREjXBpkj4F7dmsHIkbD4BROM4g2nglndujYXW5kDYPM2CvdNOyRjZGODmOAc1w2gtIuCFSOlfD2iglkFwA6IuA3ZRK3MfYs/Lw9WW46YZ6mkzo3hjjTxOqO1K5gc/gAXC+UDkL2U81oAsNi4iOwW3WHwXXUT5eBJK644zHwi213WXgkwSmc1zDTxFrrkjI2xJ3ndvXa6rIF8hXpa64urGmd1/Q7QOjAhMkErblkzHG+0kjMONt19hUpoDR4rAZIK6Rk0bLamYHtu7nDw57fFXFdNVVRxtzSPaxu67iGi/K5RDuUJpdhb6qn6s05Wyua2R3KIHM8W43tl816/05S7+sw/9xn+V1u0joxvq4B/us/yg9lVOyGJzyDkjbezQSbNG4Abz3LJ6uPGsacchOH0V7AOu2R4B3uA7R8LgeK1WhxOCa+pmjktvyPa63jY7F60GZ4T0N00W11VO528lmSLb5An3qWwfovw+CZ07muqHkC2vIkDSOI2b/FXVzrLhzwN5AQ08eEYXHTscxg9J75Dwu57rndy2DwAXuREHy9ottF+Nu8bt68WGVcsubWUzoQNgzujcXA79jCbea+sVxSKnYHylwaTl2Me/ae5gJ4KFkr6msbkpmPpoXbHVErcj8vHURO23P1n2A32KkVPGmhuDxPH+nrm6n7ja0xtA7sht4LVmrOa5sdXPT4XSC9NSvZJUvG1o1W2OHN6zy6xPhtWiyPsCbE2BNhv2ckVZ30qYSKqpw2nc8sD5JrObva9sJcxw8C0KY0PxGt6xUUdW6OUwMic2aNrmB2fN2XA37Vmg7OarOHT4niWJU9S6k6tR0sj3N1oLZHZmOYdm8nbutYc1qYaN/NByiIgIiICIvNiUsjInuij1kgaSxlw3M62wXO5BxisuWGV31Y3n2NJVW0HodbgcEQIBlpSLnbZ0jTckeLlBHQ/F8QfmxCt6vCT/AMtTkjZyc/3HetDwbDI6aCOniBEcbQ1oJJNhzJ3oPnAcOFNTQ04dm1UbI826+VoF/cucdwxlTTy07/RlY5h7swtfy3r3Igp/R/jLnxOo6js1VLaORp9Zo2Ryt5tcLeatir2lWigqXNqIJDT1cY+TmaL3H1JW+uw8lEx6azUto8UpnQkbOsRNMtO7vJHaj8CETKu6LxYbi9PUNDoJo5QeLHB3w3L2qEioWlbxLiTKSZrZIHUpkEb2hzTIJLF1jxAICvqovSZA6J1NiLRcU7y2a37CWwef5SAUq2N1Zt5P+DcO/wCig/AF9N0Rw8bqKD/tt/wpiGUOaHNILSAQRuIO4hfa57benH6V7EWtpHUopmNhz1cTSI2hgc03zBwG8WutJWcTNNRitHANracPqZO7YWRg+JcT5LR1fHwy8vudU0AcQbkW5L5NI23977V3opc3DW22LlCVUNINN2Nd1ahb1urJtkYbsj+1M8bGgct5RCSxvGJmzR01LEyWZzTI4SPdG1kY2BznNa43LiABbbY8lH1mjtbWbKypEEPGClLgXc9ZO4BxHc0BSmieDPgjL53iSqlOaaQbifVY3kxo2AefFSlfXxQMMk0jY2D1nENHtKlDrwfCYKWIQwRtjjbua0W8yeJ7yvaqfP0i0t8tPFUVR/cQvc38Zs33q2wvzNDrEXANjsIuNx70Q+0REBERAREQEREBERAVf0hZibnhtG+mjjt2nyh7335BosLeasC+JgS1wabOsbG17G2w24oKbTvqKaoiFZiRmkkNmU8ULGB3NxG1waN97gK6PaCLEXB4HaqBPSDC49b2qzEqp2rY9w2vedth+ziaNpHIK2aOYdJDCGzSmWZxL5HncXu3ho9Vo3AcggisT6PcOmdrNRqpP2kLnQv9rCF4v+Dq2L/lcWnAG5k7WTt9pAd71dl58QrGQxPlebNY0vce5ouUGW4jpji1LUupSaOpcxge9wbJCGg+iHG5GYi5XkwPpWqK6R9K3DopjldmaJwA9u52XO2zhtVelppqmmqJg4tmq3Ol278pPYYeXYACo2hdLN1+OOJ2rqAXau+wa1oJDHdzrFvmg1zB5Kqj1jW4bWakm7Is8Moj5hjg6+XuO5GdJlLYufFUMaHZSSwOAcN4u121SNNiVTi+WmiZJSwgfrkhBa4O3OghJ4mxu7gCsL0vhjFfURwtyxsldGxo22DTl2exR0x0nLlJpvGB6WYdTvlmbBW6ychz3OppjcAWaG7NjRy717a/pZoIW5nx1TQTYZoHsBPcX2ChMK0kmw9hw6Zj6iqZkFK0A3nje27LnhlsQSTuCzHpQrXunEc82uqW7Zi0nVROP0ELfs8XbyVKltrX39KZeLwYdUPB3OeY42kc73OxR1Vpri8gOSKmph3l07v7NVO6PaaoZB8qbMNjG07wOJ7geAVrQ2lNEtGzidLFVV1ZUzawEuhDxFECHEFuWMDMNnErQMIwenpmaunhZE3k0Ae08VUuhqQ9Qew/R1M7fLWEj4q9ogUPpI2oLGmmhgmcHXLJiWi1vVIBsfFTCpemlPLSPGKU2Y5LCphBJbJBuLg3g9g2gjeAQg9GD6YEzNpaqklpJX7GXAfE8gXsyRmzhuNlbF0UdSyaNkrCHMe0Pa7mCLghd6AiIgIiICIiAiIgIiICIiD5LASCQLjcbbRffbkvpEQFQ+mCuIpY6Rp7VVK2M/w29qX3C3mr4sl04qtdiwZ6tLAB3ayY3PmGtHtQeVjQAANw2DyWfaeydXrKepjADxZ9xsu6N4Iv8FoSjsbwSGqZllbtF8rhsLb8v8INkwDFGVVPFUx+jKwPHiRtB7wbhfmamwuCXSDq4e58Tqsgu2AkhxcRytmBHgrlofpQ/BoZ6apzPhIe+mlaCQJCPm3Aejc7eV7rJsIxiSCpZVNs6Rj9YL7i699vtQfoTpf05joIxFCGmte0hrrAuijdvdfeCeA8+CyPQXRsTfrU/aGY5WnbdwO1zue1RzMDrsQldUS3vIczpJNl/Ab7chuWhaOYK2ki1bXF1zmJPO3AcAglEREFj6Hj8jVt5Vcnva0rQFnvQ96Fbt/1bvyNWhIC4c0EWO0Fcog66anZG0MY0Na0WDQLADkANy7ERAREQEREBERAREQEREBERAREQFh1DUa6esqD9JUyAfdj+Tb+VbbUmzHH7J+CwvRYfqsZ55nHxLySglUREHXUQNe0se0OadhBFwV4aTR+ljIcyBgI3G1z71JIgIubIEHC5XC5QWHoeZ8nWu51b/c1oWgqgdDO2knPE1c9/J1h8Ff0BERAREQEREBERAREQf/Z")

# st.markdown(): 마크다운 문법 지원 (굵게, 기울임, 목록 등)
st.markdown("**굵은 텍스트**, *기울임 텍스트*")
st.markdown("""- 첫 번째 항목
- 두 번째 항목
- 여러 줄을 쓸 때""")

# 페이지 구조용 제목 출력
st.title("hetpa")
st.header("dino")
st.subheader("sg")

# 수평선 (구분선) 출력
st.markdown("---")  # 또는
st.divider()        # Streamlit >= 1.22 이상에서 가능

# LaTeX 수식 출력
st.latex(r"E = mc^2")
st.latex(r"\int_{a}^{b} x^2 dx = \frac{b^3 - a^3}{3}")

# 정보성 메시지 박스
st.info("ℹ️ 정보 메시지입니다.")
st.warning("⚠️ 경고 메시지입니다.")
st.success("✅ 성공 메시지입니다.")
st.error("❌ 오류 메시지입니다.")

# 이미지 출력
st.image("https://static.streamlit.io/examples/cat.jpg", caption="귀여운 고양이", use_container_width=True)
st.image("https://via.placeholder.com/300", caption="예시 이미지")

# 영상 출력
st.video("https://www.youtube.com/watch?v=4nU-Fp96p8E")
st.video("https://www.youtube.com/watch?v=B1J6Ou4q8vE")

# 오디오 출력
st.audio("https://www.soundhelix.com/examples/mp3/SoundHelix-Song-1.mp3")
st.audio("https://www.soundhelix.com/examples/mp3/SoundHelix-Song-1.mp3")

# 지도 출력
import pandas as pd
df = pd.DataFrame({"lat": [37.5], "lon": [127.0]})
st.map(df, zoom=12)

# 데이터프레임 테이블 출력
st.dataframe(pd.DataFrame({
    "이름": ["홍길동", "김철수"],
    "점수": [85, 92]
}))

st.code("""
import streamlit as st
st.title('Hello World')
""", language="python")

st.link_button("연결할 url을 이 다음 변수에 써주세요!", 'https://docs.streamlit.io/develop/quick-reference/cheat-sheet')
st.link_button("테트리오", "https://tetr.io/")

# st.tabs(["이름1", "이름2", ...]): 탭 인터페이스 생성
tab1, tab2 = st.tabs(["탭 1", "탭 2"])  # 2개의 탭 생성

with tab1:
    st.write("탭 1에 해당하는 내용입니다.")  # 첫 번째 탭에 표시할 내용
with tab2:
    st.write("탭 2에 해당하는 내용입니다.")  # 두 번째 탭에 표시할 내용

    # st.expander("제목"): 내용을 접었다 펼 수 있는 컨테이너입니다
with st.expander("ℹ️ 자세한 설명 보기"):
    st.write("여기에 상세 설명이나 보조 정보를 넣을 수 있습니다.")

# st.sidebar: 사이드바 영역에 콘텐츠를 배치합니다
st.sidebar.title("📌 사이드바 메뉴")
st.sidebar.write("안녕")

##입력
# 정수 혹은 실수 입력
age = st.number_input("나이를 입력해주세요.")
st.write(2025 - age)
st.write(f"{2025 - age} 년에 태어나셨군요!!")

# 여러 옵션 중 하나 선택
gender = st.radio("성별을 선택하세요", ["남성", "여성", "기타"])
st.write("선택한 성별:", gender)

# 드롭다운에서 하나 선택
color = st.selectbox("좋아하는 색을 선택하세요", ["빨강", "초록", "파랑"])
st.write("선택한 색상:", color)
if color == "빨강":
    st.error("빨강을 좋아하시는군요.")
elif color == ("파랑"):
    st.write("파랑을 좋아하시는군요.")

# 여러 개 선택
subjects = st.multiselect("관심 있는 과목을 선택하세요", ["수학", "영어", "과학"])
st.write("선택한 과목:", subjects)

# 범위 내 숫자 슬라이드 선택
level = st.slider("난이도를 선택하세요", 1, 10, 5)
st.write("선택한 난이도:", level)

# 날짜 입력
date = st.date_input("날짜를 선택하세요")
st.write("선택한 날짜:", date)

# 시간 입력
time = st.time_input("시간을 선택하세요")
st.write("선택한 시간:", time)

# 파일 업로드 처리
uploaded_file = st.file_uploader("파일을 업로드하세요", type=["csv", "txt", "pdf"])
if uploaded_file:
    st.success("파일 업로드 완료!")

    # 카메라로 사진 촬영
image_data = st.camera_input("사진을 찍어보세요")
if image_data:
    st.image(image_data)

    