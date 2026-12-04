from core import *
TITLE='Autonomous smart warehouse system'



def demo(root):
    edge=firmware(root,'robot'); lake=Lake(root/'inventory'); lake.commit({'sku1':{'quantity':5}},0); lake.commit({'sku1':{'quantity':4}},1); grid=[[0,0,1],[1,0,0],[0,0,0]]; path=route(grid,(0,0),(2,2)); # route search is classical planning, not a trained model
    forecast=round(sum([4,6,5])/3,2); ai={'exception':'obstacle','action':'stop and request reroute','path':path}; controller=Controller({'warehouse':1},{'warehouse':2}); controller.reconcile(); controller.actual['warehouse'][0]['healthy']=False; actions=controller.reconcile(); assert edge['obstacle_pwm']==0 and len(path)==5 and lake.read()['sku1']['quantity']==4; return {'embedded':edge,'data':lake.read(),'ml_analytics':{'moving_average_forecast':forecast,'route':path},'ai':ai,'devops':actions}
