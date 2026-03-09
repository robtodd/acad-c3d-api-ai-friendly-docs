A collection of LabelStyle objects.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      TreeOidWrapper\
        [Autodesk.Civil.DatabaseServicesTreeNodeCollectionBase](../Autodesk.Civil.DatabaseServices/TreeNodeCollectionBase.md)\
          [Autodesk.Civil.DatabaseServices.StylesStyleCollectionBase](StyleCollectionBase.md)\
            Autodesk.Civil.DatabaseServices.StylesLabelStyleCollection\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices.Styles](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public class LabelStyleCollection : StyleCollectionBase
```

#### VB

```
Public Class LabelStyleCollection
	Inherits StyleCollectionBase
```

#### C++

```
public ref class LabelStyleCollection : public StyleCollectionBase
```

The LabelStyleCollection type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Count](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/518e0884-053b-82fc-a28a-347f89c5402e.htm) | Gets the number of objects in the collection.  (Inherited from [TreeNodeCollectionBase](../Autodesk.Civil.DatabaseServices/TreeNodeCollectionBase.md)) |
|  | [DefaultLabelStyle](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c0a3c1d8-ff78-5050-e0c5-1d589fc3c2be.htm) | Gets the default values of label styles. |
|  | [Expressions](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/018fcfa5-962b-11e7-3e88-e4eadaa02063.htm) |  |
|  | [ItemInt32](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/bd46a000-13a1-9956-dd9a-31340f0acd4b.htm) | (Inherited from [StyleCollectionBase](StyleCollectionBase.md)) |
|  | [ItemString](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/142a14d2-6cb5-f8a1-e1c3-f09ba450fec6.htm) | (Inherited from [StyleCollectionBase](StyleCollectionBase.md)) |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [Add](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2f9c9d6c-ba92-6ba5-2391-e50537adf006.htm) | (Overrides [StyleCollectionBaseAdd(String)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/06c40d96-fad7-de52-bad9-a988221100a7.htm)) |
|  | [Contains(ObjectId)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/fa461ea4-8267-72c8-47a9-48e78ccaed23.htm) | Determines whether an element specified by ObjectId is in the collection.  (Inherited from [TreeNodeCollectionBase](../Autodesk.Civil.DatabaseServices/TreeNodeCollectionBase.md)) |
|  | [Contains(String)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/63e37e8d-09a6-8ec7-a2a7-d9762341c7c4.htm) | Determines whether an element is in the collection by its name.  (Inherited from [TreeNodeCollectionBase](../Autodesk.Civil.DatabaseServices/TreeNodeCollectionBase.md)) |
|  | [GetDescendantIds](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/541182a8-184a-9c9d-74f5-08ea0ea2081a.htm) | Gets the objectId collection of all descendant label style objects. |
|  | [GetEnumerator](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/3080b469-c675-e941-dda9-6a7a6268396f.htm) | Implements the method declared in the IEnumerable<T> interface. This method returns an enumerator for this collection.  (Inherited from [TreeNodeCollectionBase](../Autodesk.Civil.DatabaseServices/TreeNodeCollectionBase.md)) |
|  | [GetObjectEnumerator](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8b60ac0a-626c-baa6-26d5-87d2313ef7ef.htm) | Implements the method declared in the IEnumerable interface. This method returns an enumerator for this collection.  (Inherited from [TreeNodeCollectionBase](../Autodesk.Civil.DatabaseServices/TreeNodeCollectionBase.md)) |
|  | [Remove(Int32)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/60c396ff-f9e7-6962-ba9b-fe481af4245c.htm) | Removes a label style by index from the collection.  (Overrides [StyleCollectionBaseRemove(Int32)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/92d5da7c-3444-8580-3f7c-1345864ae48d.htm)) |
|  | [Remove(String)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1fe7ac64-27b2-ae03-afbc-28115c34c0d8.htm) | Removes a label style by name from the collection.  (Overrides [StyleCollectionBaseRemove(String)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/5d4bc727-59cb-e764-8308-141a65fd486d.htm)) |
|  | [Remove(StyleBase)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/088e44ef-49c2-5a29-ee90-204bf1ad9efc.htm) | **Obsolete.**  Removes a style by Object from the collection.  (Inherited from [StyleCollectionBase](StyleCollectionBase.md)) |
|  | [ToObjectIds](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e538479d-d035-dd0f-06ab-9aef81e94801.htm) | Gets the objectId collection of all objects in this collection.  (Inherited from [TreeNodeCollectionBase](../Autodesk.Civil.DatabaseServices/TreeNodeCollectionBase.md)) |

## Remarks

The indexers (this[string] and this[index]) are only for direct child label styles and does not include deeper descendant levels.

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices.Styles Namespace](_index.md)
