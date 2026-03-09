The ProfileViewStyleCollection class.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      TreeOidWrapper\
        [Autodesk.Civil.DatabaseServicesTreeNodeCollectionBase](../Autodesk.Civil.DatabaseServices/TreeNodeCollectionBase.md)\
          [Autodesk.Civil.DatabaseServices.StylesStyleCollectionBase](StyleCollectionBase.md)\
            Autodesk.Civil.DatabaseServices.StylesProfileViewStyleCollection\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices.Styles](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public sealed class ProfileViewStyleCollection : StyleCollectionBase
```

#### VB

```
Public NotInheritable Class ProfileViewStyleCollection
	Inherits StyleCollectionBase
```

#### C++

```
public ref class ProfileViewStyleCollection sealed : public StyleCollectionBase
```

The ProfileViewStyleCollection type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Count](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/518e0884-053b-82fc-a28a-347f89c5402e.htm) | Gets the number of objects in the collection.  (Inherited from [TreeNodeCollectionBase](../Autodesk.Civil.DatabaseServices/TreeNodeCollectionBase.md)) |
|  | [ItemInt32](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/bd46a000-13a1-9956-dd9a-31340f0acd4b.htm) | (Inherited from [StyleCollectionBase](StyleCollectionBase.md)) |
|  | [ItemString](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/142a14d2-6cb5-f8a1-e1c3-f09ba450fec6.htm) | (Inherited from [StyleCollectionBase](StyleCollectionBase.md)) |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [Add](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/987f26e6-0466-4ea7-9ab4-05c425a89bfd.htm) | (Overrides [StyleCollectionBaseAdd(String)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/06c40d96-fad7-de52-bad9-a988221100a7.htm)) |
|  | [Contains(ObjectId)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/fa461ea4-8267-72c8-47a9-48e78ccaed23.htm) | Determines whether an element specified by ObjectId is in the collection.  (Inherited from [TreeNodeCollectionBase](../Autodesk.Civil.DatabaseServices/TreeNodeCollectionBase.md)) |
|  | [Contains(String)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/63e37e8d-09a6-8ec7-a2a7-d9762341c7c4.htm) | Determines whether an element is in the collection by its name.  (Inherited from [TreeNodeCollectionBase](../Autodesk.Civil.DatabaseServices/TreeNodeCollectionBase.md)) |
|  | [GetEnumerator](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/3080b469-c675-e941-dda9-6a7a6268396f.htm) | Implements the method declared in the IEnumerable<T> interface. This method returns an enumerator for this collection.  (Inherited from [TreeNodeCollectionBase](../Autodesk.Civil.DatabaseServices/TreeNodeCollectionBase.md)) |
|  | [GetObjectEnumerator](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/8b60ac0a-626c-baa6-26d5-87d2313ef7ef.htm) | Implements the method declared in the IEnumerable interface. This method returns an enumerator for this collection.  (Inherited from [TreeNodeCollectionBase](../Autodesk.Civil.DatabaseServices/TreeNodeCollectionBase.md)) |
|  | [Remove(Int32)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/92d5da7c-3444-8580-3f7c-1345864ae48d.htm) | Removes a style by index from the collection.  (Inherited from [StyleCollectionBase](StyleCollectionBase.md)) |
|  | [Remove(String)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/5d4bc727-59cb-e764-8308-141a65fd486d.htm) | Removes a style by name from the collection.  (Inherited from [StyleCollectionBase](StyleCollectionBase.md)) |
|  | [Remove(StyleBase)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/088e44ef-49c2-5a29-ee90-204bf1ad9efc.htm) | **Obsolete.**  Removes a style by Object from the collection.  (Inherited from [StyleCollectionBase](StyleCollectionBase.md)) |
|  | [ToObjectIds](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/e538479d-d035-dd0f-06ab-9aef81e94801.htm) | Gets the objectId collection of all objects in this collection.  (Inherited from [TreeNodeCollectionBase](../Autodesk.Civil.DatabaseServices/TreeNodeCollectionBase.md)) |

## Example

####

```
 1// Get the first style in the document's collection of styles
 2
 3ObjectId profileViewStyleId = doc.Styles.ProfileViewStyles[0];
 4ProfileViewStyle oProfileViewStyle = ts.GetObject(profileViewStyleId, OpenMode.ForRead) as ProfileViewStyle;
 5
 6// Adjust the top axis.  Put station information here, with the title
 7// at the far left.
 8oProfileViewStyle.GetDisplayStylePlan(ProfileViewDisplayStyleType.TopAxis).Visible = true;
 9oProfileViewStyle.TopAxis.MajorTickStyle.LabelText = "<[Station Value(Um|FD|P1)]> m";
10oProfileViewStyle.TopAxis.MajorTickStyle.Interval = 164.041995;
11oProfileViewStyle.TopAxis.TitleStyle.OffsetX = 0.13;
12oProfileViewStyle.TopAxis.TitleStyle.OffsetY = 0.0;
13oProfileViewStyle.TopAxis.TitleStyle.Text = "Meters";
14oProfileViewStyle.TopAxis.TitleStyle.Location = Autodesk.Civil.DatabaseServices.Styles.AxisTitleLocationType.TopOrLeft;
15
16// Adjust the title to show the alignment name
17oProfileViewStyle.GraphStyle.TitleStyle.Text = "Profile View of:<[Parent Alignment(CP)]>";
```

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices.Styles Namespace](_index.md)
